"""Prepare a private batch of reviewed Git patches without modifying consumer checkouts."""
import hashlib
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEMPLATE = 'agent_guidance/root-agents-template.md'
SKILLS = 'agent_guidance/canonical_shared_skills'
RUNNERS = 'agent_guidance/canonical_shared_agents'
SECTION = re.compile(r'^## Universal Guidance from EngineeringHandbook Template[ \t]*\n(.*?)(?=^#{1,2} |\Z)', re.M | re.S)


def git(repo, *args):
    return subprocess.check_output(['git', '--no-optional-locks', '-C', repo, *args])


def value(repo, *args):
    return git(repo, *args).decode().rstrip('\n')


def nested(data):
    return re.sub(r'^#', '##', data.decode(), flags=re.M).strip()


def catalogue():
    sources = {}
    for path in value(ROOT, 'ls-files', SKILLS, RUNNERS).splitlines():
        p = Path(path)
        if p.is_relative_to(SKILLS):
            dest = Path('.agents/skills') / p.relative_to(SKILLS)
        elif str(p.parent) == RUNNERS and p.suffix == '.toml':
            dest = Path('.codex/agents') / p.name
        else:
            continue
        sources[dest] = p

    known = set()
    for line in value(ROOT, 'log', '--format=', '--raw', '--no-abbrev', '--no-renames',
                      '--', SKILLS, RUNNERS).splitlines():
        if line.startswith(':'):
            fields, path = line.split('\t', 1)
            known.add((Path(path), fields.split()[3]))
    versions = {nested(git(ROOT, 'show', f'{rev}:{TEMPLATE}'))
                for rev in value(ROOT, 'log', '--format=%H', '--', TEMPLATE).splitlines()}
    return sources, known, versions


def changes(repo, sources, known, versions):
    result = {}
    root = repo / 'AGENTS.md'
    if root.is_symlink():
        raise ValueError('symlinked AGENTS.md')
    data = root.read_bytes() if root.exists() else b''
    text = data.decode().replace('\r\n', '\n')
    match = SECTION.search(text)
    current = nested((ROOT / TEMPLATE).read_bytes())
    if not match:
        print('  No universal section, skipping AGENTS.md')
    elif match[1].strip() == current:
        pass
    elif match[1].strip() not in versions:
        print('  Unrecognised universal section, skipping AGENTS.md')
    else:
        body = '\n' + current + ('\n\n' if match.end() < len(text) else '\n')
        updated = text[:match.start(1)] + body + text[match.end(1):]
        result[Path('AGENTS.md')] = updated.replace('\n', '\r\n' if b'\r\n' in data else '\n').encode()

    files = sources.copy()
    bundles = {p.parent for p in sources if p.name == 'SKILL.md'}
    for name in value(repo, 'ls-files', '.agents/skills').splitlines():
        path = Path(name)
        if Path(*path.parts[:3]) in bundles:
            files[path] = Path(SKILLS) / path.relative_to('.agents/skills')

    for dest, source in files.items():
        local = repo / dest
        if local.resolve() != local or local.is_symlink():
            raise ValueError(f'symlink at {dest}')
        old = local.read_bytes() if local.exists() else None
        new = (ROOT / source).read_bytes() if dest in sources else None
        if old == new:
            continue
        if old is not None and (source, value(ROOT, 'hash-object', local)) not in known:
            raise ValueError(f'local content at {dest}')
        result[dest] = new
    return result


def make_patch(repo, edits):
    # Let Git encode additions, deletions, binary data and exact line endings.
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        git(temp, 'init', '-q')
        for dest in edits:
            if (repo / dest).exists():
                (temp / dest).parent.mkdir(parents=True, exist_ok=True)
                (temp / dest).write_bytes((repo / dest).read_bytes())
        git(temp, 'add', '-f', '.')
        for dest, data in edits.items():
            if data is None:
                (temp / dest).unlink()
            else:
                (temp / dest).parent.mkdir(parents=True, exist_ok=True)
                (temp / dest).write_bytes(data)
        for dest, data in edits.items():
            if data is not None and not (repo / dest).exists():
                git(temp, 'add', '-N', '-f', '--', dest)
        return git(temp, 'diff', '--binary', '--full-index', '--no-ext-diff', '--src-prefix=a/', '--dst-prefix=b/')


def prepare(repo, catalogue, batch, number):
    if Path(value(repo, 'rev-parse', '--show-toplevel')) != repo:
        raise ValueError('not a checkout root')
    branch = value(repo, 'branch', '--show-current')
    if not branch:
        raise ValueError('detached HEAD')
    head = value(repo, 'rev-parse', 'HEAD')
    tracking = value(repo, 'for-each-ref', '--format=%(upstream:remotename) %(upstream:remoteref)',
                     'refs/heads/' + branch).split()
    local = not tracking and not value(repo, 'remote')
    destination = 'local commit' if local else '/'.join(tracking).replace('/refs/heads/', '/')
    print(' ', branch, '->', destination or 'no upstream')
    if value(repo, 'status', '--porcelain'):
        raise ValueError('working tree or index has changes')
    edits = changes(repo, *catalogue)
    if not edits:
        print('  Current')
        return
    if local:
        remote = target = url_hash = '-'
    else:
        if len(tracking) != 2 or tracking[0] == '.' or not tracking[1].startswith('refs/heads/'):
            raise ValueError('no remote branch upstream')
        remote, target = tracking
        ahead, behind = value(repo, 'rev-list', '--left-right', '--count', 'HEAD...@{u}').split()
        if ahead != '0':
            raise ValueError(f'{ahead} unpushed commits')
        url = value(repo, 'remote', 'get-url', '--all', remote)
        if '\n' in url or url != value(repo, 'remote', 'get-url', '--push', '--all', remote):
            raise ValueError('multiple or different push destinations')
        url_hash = hashlib.sha256(url.encode()).hexdigest()
    patch = batch / f'{number}.patch'
    patch.write_bytes(make_patch(repo, edits))
    git(repo, 'apply', '--check', '--cached', patch)
    print(value(repo, 'apply', '--stat', patch))
    fields = [str(number), str(repo), branch, head, remote, target,
              url_hash, value(repo, 'hash-object', patch)]
    if any('\t' in s or '\n' in s for s in fields):
        raise ValueError('unsupported path or branch')
    return '\t'.join(fields) + '\n'


def main():
    if value(ROOT, 'status', '--porcelain', '--', SKILLS, RUNNERS, TEMPLATE):
        sys.exit('Commit canonical guidance changes before preparing a batch')
    paths = sys.argv[1:]
    if not paths:
        listing = Path.home() / '.config/daniels_engineering_handbook/consuming_repos.md'
        for line in listing.read_text().splitlines():
            if line.startswith('- '):
                match = re.fullmatch(r'- `([^`]+)`', line.strip())
                if not match:
                    sys.exit(f'Expected one checkout path in {line}')
                paths.append(match[1])
    if not paths:
        sys.exit('No checkout paths supplied')
    batch = Path(tempfile.mkdtemp(prefix='handbook-'))
    sources = catalogue()
    rows = []
    for number, repo in enumerate(dict.fromkeys(Path(p).expanduser().resolve() for p in paths)):
        print(repo)
        try:
            row = prepare(repo, sources, batch, number)
            if row:
                rows.append(row)
        except (ValueError, OSError, subprocess.CalledProcessError) as error:
            (batch / f'{number}.patch').unlink(missing_ok=True)
            print('  BLOCKED', error)
    if rows:
        (batch / 'plan.tsv').write_text(''.join(rows))
        tmp = os.environ.get('TMPDIR')
        argument = shlex.quote(str(batch))
        if tmp and Path(tmp).resolve() == batch.parent.resolve():
            argument = '"${TMPDIR%/}/' + batch.name + '"'
        print('./src/sync-guidance.sh ' + argument)
    else:
        batch.rmdir()
        print('No eligible changes')


if __name__ == '__main__':
    main()
