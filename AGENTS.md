# Engineering handbook

Duplication of shared engineering knowledge between [agent guidance](agent_guidance/) and [human guidance](human_guidance/) is intentional and welcome. Agent guidance uses skills and task-specific references for LLMs. Human guidance uses style guides, examples and background for engineers writing code or reviewing agent output.

When changing shared guidance, check the corresponding material for both audiences and keep the underlying advice aligned. Write each version in the form its readers can use, following established patterns.

## Agent Guidance and Setup

### Where guidance belongs

| Put it in | When the guidance applies | Example |
|---|---|---|
| `AGENTS.md` | Whenever an agent works in the repository or subtree. Put a rule in the narrowest scope that covers its consumers. | The test projects use xUnit and Moq. The repository root directs agents working on a client to its nested instructions. |
| A skill | When a recognisable task calls for a procedure or focused expertise. A skill can be shared across repositories or owned by one project. | Designing a regression test, modifying an Avalonia view or reviewing a C# change. |
| Project documentation | When the agent needs the authoritative description of an architecture, component or domain contract. Link to the relevant section from the applicable skill or instructions. | A design-system component's states, tokens and reference implementation. |

A rule can apply throughout one subtree even when a skill spans several subtrees. For example, the tests' `AGENTS.md` can name the repository's runner, while the testing skill explains how to choose a test boundary. A database integration test uses both.

### Discovery and application

Codex can select a skill from its name and description, or the user can invoke it explicitly. Use `AGENTS.md` to name a required skill where the task has a clear trigger.

Codex discovers project instructions along the path from the repository root to its working directory at startup. In a root-started chat, an explicit route in root `AGENTS.md` tells the agent which deeper instruction files to open for the task. [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance)

### Progressive disclosure

The skill description identifies the task. Its `SKILL.md` gives the working instructions and explains when to open each supporting file. Keep shared detail under the skill's `references/` directory and link to it relative to the skill root. For example, a C# change that adds a cached service may call for both dependency-lifetime and cache-consistency guidance. [Agent Skills specification](https://agentskills.io/specification#progressive-disclosure)

A consuming repository can extend a shared skill with its own references. Under the `EngineeringHandbook` convention, the shared skill explicitly directs the agent to the repository-relative file `.agents/skill-references/<skill-name>/INDEX.md` if it exists. The index names concrete triggers and links to local details or project documentation. For example, the testing index can point to the project's cleanup rules when a test writes to its integration database. This uses ordinary workspace file reads. The shared skill owns the lookup instruction, and the consuming repository owns the index and its contents.

### Updating consuming repositories

The maintainer copies and updates [shared skills](agent_guidance/canonical_shared_skills/) and [runners](agent_guidance/canonical_shared_agents/) manually in the repositories that use them (or makes changes to these files simultaneously across repos). The small number of local checkouts and the expected stability of the shared guidance keep this manageable.

### Defined Agents (Runners)

Keep the canonical TOML definitions for custom subagents in [canonical_shared_agents](agent_guidance/canonical_shared_agents/). Copy them verbatim by hand into the consuming repository’s `.codex/agents/` directory. Use the same runner name in the filename and the TOML `name` field. [Codex custom agent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema)

In the consuming repository’s `AGENTS.md` or skills, say when to delegate and name the subagent to spawn. Give the subagent the repository root or working directory and a concrete question, review scope or exact command as applicable. Include prerequisites and expected output paths for verification commands. The subagent returns evidence and blockers, and the parent interprets the result and owns remediation. [Codex delegation triggers](https://learn.chatgpt.com/docs/agent-configuration/subagents#triggering-subagent-workflows)

