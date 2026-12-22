---
title: 'Software Engineering with AI Agents - training and consulting'
createdAt: '2026-06-28'
updatedAt: '2026-12-22'
published: true
description: 'Training and consulting on how to organize your repository and the process of working with AI coding agents: from preparing a task, through planning and implementation, to testing and review.'
hideArticleFooter: true
hideSubscribe: true
banner: './banner.png'
bannerAlt: 'Claude Code standardizing agent work in a monorepo'
language: 'en'
translations:
  pl: 'ai-engineering'
---

This training is about setting up the whole software delivery cycle - repository, architecture, tooling, process, and organization - so teams can work with AI coding agents in a repeatable and controlled way, and keep the resulting code maintainable. It helps teams gradually adopt AI-first engineering practices: from diagnosing the current setup to spreading working practices across the organization.

Most engineering teams already have access to AI tools, but the work is still ad hoc: one person uses a browser chat, someone else runs an agent in a terminal, and no one has agreed on how to work this way as a team, safely and repeatedly. The problem is rarely the license. More often, the team lacks a shared workflow, repository standards, and enough shared know-how.

I offer training and consulting on how to organize the repository and the whole process of working with AI coding agents: from preparing a task, through planning and implementation, to testing and review. The focus is setup and process, not prompt tricks. The goal is repeatable, maintainable engineering with AI - not one-off vibe coding that breaks at the first substantial change.

I keep the approach deliberately lightweight: we start with the smallest thing that removes your current bottleneck, then extend the setup only when it pays off - without building a large framework upfront. Humans remain responsible for engineering decisions and for what goes to production.

## Who this is for

- Engineering teams that already use AI tools, but want to move from "we have tool licenses" to "we have a workflow".
- Tech leads, staff/principal engineers, and engineering managers responsible for rolling out AI coding agents across several teams.
- Regulated or security-sensitive environments where agent use needs to be productive and controlled.
- Individual engineers and small teams that are just moving beyond "chat and autocomplete" into repository-level agent work, or already work that way and want to upgrade their approach.

## Does any of this sound familiar?

Before the training, I ask what makes working with agents hard for the team. Similar situations keep coming up in the answers:

- **Everyone works with agents in their own way.** There are no shared rules, or not everyone follows them.
- **Review cannot keep up with the code.** A pull request is written quickly, but reviewing it can take half a day.
- **Review with an agent never ends.** The reviewer finds new problems in every round.
- **The agent does not stick to the scope or the project structure.** It changes things nobody asked for, duplicates existing code, or puts the change in the wrong place.
- **The agent's plan runs to several pages.** Someone then has to read it and correct it.
- **Nobody knows what to write down for the agent, or where.** What goes into `AGENTS.md`, what deserves a skill, and what the agent will find in the code on its own.
- **One task needs changes in several repositories or microservices.** Sometimes it ends up as a separate implementation in each of them.
- **Models and subscriptions are hard to choose.** It is easy to burn through tokens or hit the limit.

I cover each of these situations in the program below.

## Program

The program has four blocks. I adjust the order and weight of the topics to your stack, your experience, and the problems you report before the training.

### 1. Repository and working environment for agents

What the agent should know about the project and where to write it down, so you do not explain the same thing with every task.

- Current state and diagnosis: what a mature AI coding agent setup looks like in 2026, and how vibe coding differs from deliberate engineering with AI. We identify your current maturity level - from browser chat through IDE and terminal agents to subagents and cloud agents - so the rest of the program has a clear reference point.
- Models, tools, reasoning effort, costs, and vendor independence: explicit model choice instead of "auto" mode, subscription vs per-token billing, and instructions and skills that can move between tools.
- Repository preparation: a small `AGENTS.md` as the repository map and the place for hard rules, plus documentation the agent reaches for when it needs it.
- Context, session memory, and subagents: long sessions, context compaction, and handing work over between sessions.
- Skills, CLI, and MCP: when to write a skill and when a plain Markdown file is enough.
- Permissions and security: sandboxing and allow/ask/deny rules, access to secrets and production data, write boundaries (for example draft PRs only, no agent merge), prompt injection from tickets, documents, and MCP, and read-only access to logs and databases.

### 2. From requirements to implementation

An agent that knows the project can still correctly implement a task it has misunderstood. So I move much of the work up front: agreeing on the task, writing the plan, and reviewing it.

- Specification, acceptance criteria, and task scope: how to get from an incomplete ticket to a description the agent can start from, and how the agent asks about missing decisions before it writes any code (grilling).
- Architecture, module boundaries, and contracts, plus rules enforced automatically by types, linters, tests, and CI.
- Planning: a short plan for small tasks, and for larger or risky ones a plan saved in a file that a new session can continue from.
- Plan review by a human and an independent agent before any code is written.
- Implementation based on the plan, in small stages that can each be verified.
- Working with existing code, refactoring, and using design systems.

### 3. Tests, review, and quality

When an agent writes the code, implementation speeds up and the queue moves to review and QA. One review at the end is not enough, so I split the checks into several layers and start them earlier.

- Test strategies, browser automation, and verifying behavior: the agent provides evidence that the change works, for example a test result, a browser screenshot, or an API call.
- Local review by an independent agent before the pull request, and judging its comments: which to accept, which to reject, and when to stop the fix loop.
- Pull request and change explanation: a description that gives the reviewer a map of the change and points to the places that need human attention.
- Review bots and CI checks: where they help and where they do not.
- Deployment, observability, and rollback.

### 4. Parallel work and team process

Once the process works for one change, we extend it to several sessions, several repositories, and the whole team.

- Worktrees and environment isolation: ports, databases, test data, and cleanup after the task.
- Multi-repo, microservices, and dependencies between projects: how to give the agent the context of several services and carry one change through several repositories.
- Coordinating several agents: separate sessions, subagents, and the cost of context switching for the human.
- Improving documentation, instructions, skills, and the process based on the agent's mistakes.
- Shared working rules and ownership in the team: who maintains instructions and skills, what we agree on together, and what stays with the teams.
- Quality metrics, and comparing models and ways of working on your own tasks.
- Gradual adoption of agent work and anti-patterns: one giant instruction file, empty docs folders created "for the future", and heavy policy sets without pilots or data.
- Extending the practices to more teams (optional).
- A plan for the first steps after the training.

## How the training works

- Before the training, I ask participants what they need, in a call or a survey: their projects, tools, and the problems that kept coming back in recent weeks. I use that to choose the scope and the order of topics.
- I combine explanations with demos in a repository and hands-on exercises. Participants work on their own repositories or on a prepared application.
- The materials and exercises work with Codex, Claude Code, and GitHub Copilot CLI. I write instructions and skills so that they can move between tools.
- I assume participants' experience may differ from mine, and I encourage questions and examples from their own work. There is a reason "it depends" is one of the most common phrases in our industry, and participants' examples help establish what it depends on in their situation. I describe this approach in a separate post (in Polish): [Jak rozmawiam o doświadczeniach](/jak-rozmawiam-o-doswiadczeniach/).

## Ways to work together

Every company is at a different stage and has different problems, so we first check what already works and what is actually missing. The format follows from that:

- **Team training** - remote or on-site. One full day or several shorter sessions, for example four four-hour sessions.
- **Deep dive** - two or three selected topics from the program, for example review and quality, or work across several repositories.
- **Follow-up after the training** - after about two weeks of independent work. We build the agenda from the topics and problems participants bring.
- **Consulting and adoption support** - work on your repository and your tasks: 1:1 consulting, office hours, paired coding sessions. I can also help put together an adoption plan: what to do in the first 2-4 weeks, what to do over the following 2-3 months, what not to touch yet, who owns what, and how to tell whether to extend agent work to more teams or pause. Ownership of standards, exceptions, and long-term maintenance stays with you.
- **Consulting and mentoring for individuals** - a single session on a specific topic, or a series of meetings around your own project.

Scope, length, and pricing are set after a short call, once I understand your team size, stack, and goals.

## What you get after the training

- A repository with the materials: a summary of each topic, exercise instructions you can finish on your own, templates (for example permission settings and worktree setup), and links to sources.
- Email support for an agreed period after the training. Participants can write to me with questions and specific cases, and we set up a short call if needed.

If you work on your own repository, you leave the training with a first version of your instructions and your way of working - a starting point for further improvements. In my own work, I check the agent's output closely at first and correct the instructions after its mistakes, and I give it more autonomy gradually, task by task.

## Where this comes from

Day to day, I work as a software engineer on an AI product. Most of my time goes into organizing work with AI coding agents in a large, existing repository, so that the agent delivers high-quality code in a repeatable way. Since 2012 I have worked at startups and on long-lived legacy systems - as a developer, architect, and tech lead, among other roles.

The materials come from how I work with agents myself and from the problems I solve day to day. I also build my own tools for this work and publish some of them:

- [repo-harness](https://github.com/kjendrzyca/repo-harness) - skills for preparing a repository for agents: writing the first instructions and auditing them, a plan template for larger tasks, local review, and explaining the changes in a pull request.
- [public-skills](https://github.com/kjendrzyca/public-skills) - other skills I use, including ones for handing work over between sessions and for explaining a system with diagrams.
- [multi-repo-demo](https://github.com/kjendrzyca/multi-repo-demo) - an example of working on several repositories at once: separate worktrees, setup scripts, and environment isolation.

I have delivered training for a platform team, a small development team, and a group of developers from a large organization working on microservices, as well as 1:1 consulting.

## Next step

If this sounds relevant, reach out on [Instagram](https://instagram.com/kjendrzyca/), [LinkedIn](https://www.linkedin.com/in/kjendrzyca/), or by email at [kontakt@krzysztof.io](mailto:kontakt@krzysztof.io). A short note about your team, stack, and the main bottleneck with AI coding agents is enough.

If there is a fit, we can schedule a short scoping call (30-45 min). We will map your setup and goals. Based on that, I will come back with a proposal covering scope, format, timeline, and pricing.
