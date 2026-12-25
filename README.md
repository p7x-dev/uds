# Ultimately Debugging System For AI Coding

Ultimately Debugging System is an agent skill for investigating software defects, verifying repairs, and preserving evidence-backed lessons across sessions. It covers regressions, build and integration failures, performance problems, and issues in interactive applications.

## Use the skill

Install this directory as an `autonomous-debugging` skill in your agent host, keeping `SKILL.md`, `references/`, and `runtime/` together. In Codex, you can invoke it with `$autonomous-debugging` and describe the expected and observed behavior. For example, ask it to debug a settings window that closes when you click Save.

The agent discovers how to run the project, reproduces the issue, tests hypotheses, and verifies the repair against the original failure and relevant regression checks. For interactive applications, it uses runtime observations such as screenshots and application state. To investigate without making persistent application edits, use the skill’s `diagnose` operation.

## Repository guide

- [Skill instructions](SKILL.md) define the workflow, supported operations, and completion criteria.
- [Debugging loop](references/debugging-loop.md) and [feedback loop](references/feedback-loop.md) describe how to investigate failures and reassess evidence.
- [Knowledge protocol](references/knowledge.md) covers storing, validating, and transferring lessons.
- [Interactive debugging](references/games-mods-desktop.md) and [runtime tools](references/runtime-mcp.md) cover games, mods, desktop apps, and MCP verification.
- [Goal orchestration](references/goals.md) describes how to track dependencies, acceptance criteria, and progress.

## Runtime helpers

- The [goal tracker](runtime/GOALS.md) records tasks and evidence in a local state file and runs with Python 3.
- The [MCP client](runtime/README.md) connects to an approved local stdio server when the agent host lacks native MCP tools. Its Python dependencies and configuration are documented in the runtime guide.

The [offline setup guide](runtime/README.md#offline-installation-and-diagnostics) covers bundled wheels for Linux x86-64 with CPython 3.14, environment checks and call history.

The skill also runs a code quality review gate after repairs. It checks the full diff with project-provided tools and asks the agent to fix confirmed, relevant findings before completion.

The final review also checks that changes stay within the task scope, preserve existing user edits, and update relevant documentation when behavior or setup changes.

Completion reports include verified evidence, actual check results, security and edge-case findings, scope and documentation review, and remaining unknowns.
