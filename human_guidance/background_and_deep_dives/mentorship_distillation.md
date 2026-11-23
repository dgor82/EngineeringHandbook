
# Engineering Judgement — Lessons from Mentors

*Drawn from Daniel's conversations with technical mentors.*

- [Engineering Judgement — Lessons from Mentors](#engineering-judgement--lessons-from-mentors)
  - [Introduction](#introduction)
  - [The Journey of Developer Maturity](#the-journey-of-developer-maturity)
    - [The Shu-Ha-Ri Model of Learning](#the-shu-ha-ri-model-of-learning)
    - [Understanding the Layers Below](#understanding-the-layers-below)
    - [Cross-Paradigm Learning](#cross-paradigm-learning)
  - [Engineering Principles in Practice](#engineering-principles-in-practice)
  - [Continuous Integration: Historical Context and Nuance](#continuous-integration-historical-context-and-nuance)
    - [The Evolution of Code Review](#the-evolution-of-code-review)
    - [Truly Continuous Integration](#truly-continuous-integration)
  - [Architecting for Uncertainty](#architecting-for-uncertainty)
    - [Risk-First Implementation](#risk-first-implementation)
    - [The Tension Between YAGNI and Anticipatory Design](#the-tension-between-yagni-and-anticipatory-design)
    - [Technical Debt as a Tool](#technical-debt-as-a-tool)
  - [Documentation: Purpose-Driven Approach](#documentation-purpose-driven-approach)
  - [Conclusion: The Art of Balance](#conclusion-the-art-of-balance)

## Introduction

Software development is not simply about following a set of prescribed rules; it involves navigating complex trade-offs and understanding the historical contexts of various practices. 

The insights in this document don't replace CheckMade's style guide and architecture documentation, but rather complement them by providing deeper context, history and nuance for why certain approaches were chosen and when they might be adapted. By understanding both the rules and their rationale, developers can make more thoughtful decisions when faced with the inevitable gray areas that arise in complex software projects.

This document represent hard-won wisdom from industry veterans with decades of experience across different programming paradigms, platforms, and organizational structures. This document deliberately explores the gray areas and complexities that often don't fit neatly into prescriptive guidelines but nevertheless inform thoughtful software development.

## The Journey of Developer Maturity

### The Shu-Ha-Ri Model of Learning

Software development mastery follows a pattern similar to the Japanese martial arts concept of Shu-Ha-Ri, which describes three stages of learning:

1. **Shu (Obey)**: At this beginning stage, developers follow rules and patterns without question, building a solid foundation of practices. Beginners need clear guidance and consistent patterns to internalize fundamental principles.

2. **Ha (Digress)**: As intermediate developers grow in experience, they begin to question rules and explore alternatives. They understand when established patterns might not be optimal and start to adapt them contextually.

3. **Ri (Separate)**: Advanced developers integrate principles so deeply that they transcend formal structures. They can innovate beyond established patterns, having internalized the underlying principles that guided the original rules.

This model helps explain why CheckMade's style guide is valuable, but also why it must be applied with judgment rather than dogmatically. It also explains why senior developers might seem to "break the rules" in ways that actually demonstrate deeper understanding rather than carelessness.

The professional journey in software engineering isn't about simply accumulating knowledge about languages and frameworks, but about developing judgment about when and how to apply different approaches.

### Understanding the Layers Below

One crucial aspect of developer growth not explicitly stated in our style guide is the importance of understanding the level immediately beneath the one at which you're working. For CheckMade's .NET developers, this means having at least a working understanding of the CLR, memory management patterns, and how garbage collection works.

This knowledge becomes particularly relevant when:
- Diagnosing unexpected performance bottlenecks
- Investigating memory leaks
- Optimizing resource-intensive operations
- Understanding the implications of certain language features

While not every developer needs to write assembly code, everyone benefits from understanding how their high-level code translates to lower-level operations. This prevents the development of "magical thinking" about how code works and enables more effective problem-solving when issues arise.

### Cross-Paradigm Learning

CheckMade's approach emphasizes C# with functional programming principles. However, there's substantial value in exploring radically different programming paradigms. Exposure to languages with fundamentally different approaches—whether purely functional languages like Haskell, logic-based languages like Prolog, or dynamically typed languages like Ruby—expands a developer's conceptual toolkit.

Daniel describes how exploring Scheme, Rust and Smalltalk changed the questions he asks about everyday C# code in [What Other Computing Traditions Can Teach Us](curiosity_essay.md).

## Engineering Principles in Practice

**Spend the owner's attention on choices that matter to someone.** Suppose two thermostat settings arrive together and there is no way to tell which the person intended. Even if that happens often, specifying an elaborate tie-break buys the user little. An interrupted save that could lose someone's work is a product decision worth discussing. Ask both whether the case arises and who would care which outcome they get.

**Give the rule an owner that can enforce it.** If a web endpoint and a background job can both cancel an order, an eligibility check in the endpoint protects only one route. An order that controls its own cancellation can enforce the rule for both. The coordinator still has a job to do. It loads the order and saves the outcome. When a change calls for the same new boilerplate at a dozen call sites, look for the decision each caller has been asked to make.

**Make a diagnosis predict something.** An expired coupon reportedly gives a discount of five. First get a focused test to reproduce that five. If it gives three, there is still something to learn about the input, the configuration or the failure itself. Once the reproduction holds, change the expectation to zero and read the failure before repairing the code. The same test can now demonstrate the repair and protect the intended rule.

**Ask what else could give you a passing test.** A billing test cancels a subscription and finds no charges. Skipping the billing run altogether would give it the same answer. Give the subscription a payment that would otherwise fall due, run billing through that date, then inspect the charges. Asking what mistake an assertion would let through can improve a test more than adding another input case.

**Choose the next experiment by the decision it will settle.** A full dataset might take hours to prepare. A representative slice may let the owner decide today whether the output is useful. A question about peak load needs the volume and arrival rate that put the system under pressure. Agree what can be learned from the smaller run and reserve the expensive one for the question that needs it.

**Leave enough evidence to explain a production decision.** Imagine investigating a filter that discarded a product someone expected to see. A log entry giving the threshold, the number of products considered and a few representative exclusions with their reasons lets an operator reconstruct the decision. Recording entire requests costs space and can expose private data while still leaving the threshold a mystery.

**Verify the promise where it reaches the user.** Opening an exported file as CSV establishes that it parses. Selecting a particular table in the interface, exporting it and inspecting the rows establishes which data the person actually receives. The same reasoning applies to delivery. When someone asks for a working installation, check the installed version through the route they will use.

**Keep the reason when the mechanism changes.** A completed specification may contain one sentence explaining why a caller can omit a minimum-size check. The receiving service already ignores undersized requests. That fact belongs beside the integration even after the task list has served its purpose. A future engineer can then judge what needs to change if the service contract changes.

## Continuous Integration: Historical Context and Nuance

### The Evolution of Code Review

CheckMade's [continuous integration workflow](../../../CheckMadeWiki/devOPs/cicd/cicd_workflow.md) (no public access) includes specific practices around code reviews and branch management, but understanding the historical context adds valuable perspective:

The pull request (PR) workflow now common across the industry originated with GitHub's need to handle submissions from unknown contributors to open source projects. Before this, established teams used different review mechanisms ranging from pair programming to post-commit reviews.

When commercial software teams adopted GitHub's PR model for internal development, they inherited a process designed for different circumstances—open source projects with untrusted contributors rather than cohesive teams. This can introduce unnecessary delays in integration when adopted without consideration.

### Truly Continuous Integration

CheckMade aspires to true continuous integration, where:
- Most feature branches are short-lived
- Integration happens frequently
- The main branch remains deployable at all times

Many teams claim to practice CI while maintaining long-lived feature branches and infrequent integrations. This "pseudo-CI" loses many of the benefits of genuine continuous integration:
- Reduced merge conflicts
- Earlier discovery of integration issues
- More frequent feedback on how changes interact with the larger system

These insights have shaped CheckMade's approach to branch management and integration, balancing thorough code review with frequent integration.

## Architecting for Uncertainty

### Risk-First Implementation

When deciding what to implement first in a new project, three common approaches exist:

1. **Infrastructure-First**: Start with architectural foundations and infrastructure (traditional approach from the 1980s-1990s)
2. **Business Value-First**: Deliver whatever provides maximum business value immediately (classic Agile approach)
3. **Risk-First**: Address the most uncertain or risky aspects of the project first

CheckMade often favours the risk-first approach, particularly for innovative projects with significant technical or domain uncertainties. This means tackling the aspects of the system that keep you up at night—whether those are technical risks, knowledge gaps, or critical business assumptions that need validation.

This approach doesn't necessarily conflict with delivering business value, but it recognizes that addressing major risks early often saves significant rework later, even if it means delaying some immediately valuable features.

### The Tension Between YAGNI and Anticipatory Design

CheckMade's architecture attempts to navigate the tension between two seemingly contradictory principles:

1. **YAGNI (You Ain't Gonna Need It)**: Avoid building features or flexibility you don't currently need, as championed by the Pragmatic Programmer
2. **Anticipatory Design**: Design with future changes in mind, as advocated in Design Patterns literature

This apparent contradiction makes more sense when viewed historically. The YAGNI principle arose as a reaction to the prevalent over-engineering of the 1990s, when speculative flexibility often created unnecessary complexity without delivering value.

In practice, experienced architects recognize that both principles have merit in different contexts:
- Use YAGNI when the cost of adding flexibility later is low
- Use anticipatory design when future needs are highly predictable or when retrofitting would be prohibitively expensive

CheckMade handles this tension by designing clear boundaries between components while keeping internal implementations simple, allowing for future extension without speculative complexity.

### Technical Debt as a Tool

While CheckMade generally strives for high code quality, it's important to recognize that technical debt isn't always negative—sometimes it's a conscious investment decision. The key distinction is between:

1. **Unconscious Technical Debt**: Incurred through poor practices or lack of experience, without awareness of the future costs
2. **Strategic Technical Debt**: Deliberately taken on with clear understanding of the trade-offs involved

Strategic technical debt may be appropriate when:
- Product-market fit is still uncertain and rapid experimentation is needed
- Meeting a critical market window requires temporary compromises
- A temporary solution enables learning that will inform a better permanent implementation

The key is making these decisions consciously, rather than drifting into debt through inattention, and having a plan for eventual repayment.

## Documentation: Purpose-Driven Approach

CheckMade distinguishes between different types of documentation based on their intended audience and longevity:

1. **Decision Support Documents**: Created to facilitate specific decisions and may be archived after the decision is made
2. **Architectural Documentation**: Long-lived documentation describing system structure and rationale
3. **Self-Documenting Code**: Clear naming and structure that reduces the need for inline comments
4. **Code Comments**: Reserved for explaining non-obvious decisions or external constraints

Documentation is created with a clear understanding of how long it's expected to remain relevant and who needs to use it. This prevents both under-documentation (where crucial context is lost) and over-documentation (where maintaining documentation becomes burdensome without providing value).

Comments within code are used sparingly, focusing on the "why" rather than the "what" when the rationale for a decision isn't obvious from the code itself.

## Conclusion: The Art of Balance

Software development at its highest level involves balancing competing forces:
- Flexibility vs. simplicity
- Speed of delivery vs. technical excellence
- Abstract principles vs. pragmatic realities

CheckMade's approach acknowledges these tensions without pretending they can be resolved through simple rules. Instead, it cultivates judgement about when to apply different practices based on context-specific factors.
