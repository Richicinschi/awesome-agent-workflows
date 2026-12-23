# Awesome Agent Workflows

**How one person runs up to ten coding agents at once, what broke, and the checks that catch it now.** 14 workflow cards from real work, for Claude Code, Codex CLI and other coding agents.

What broke:

- [Ways a green test suite proved nothing](examples/field-story-tests-that-cannot-fail.md). You could delete two parts of a points total, and no test went red.
- [When the verification evidence itself was wrong](examples/field-story-verification-evidence-lied.md). 17 tests turned into skips, and the suite still said "857 passed".
- [A guardrail built for one agent blamed everyone at ten](examples/field-story-one-guardrail-ten-agents.md). It stopped sessions over files that belonged to other agents.

Put the cards into Claude Code:

```text
/plugin install agent-workflows --marketplace Richicinschi/awesome-agent-workflows
```

Or into Codex CLI, GitHub Copilot CLI, Grok Build, OpenCode, Gemini CLI and Antigravity, with one line for all of them, in your terminal. It needs GitHub CLI 2.96.0 or later ([what it does, and how to undo it](#install-as-agent-skills)):

```bash
gh skill install Richicinschi/awesome-agent-workflows --all --agent universal --scope user
```

| Your situation | Card |
| --- | --- |
| The agent says it is done, and you do not trust it | [Fresh-Context Code Review](workflows/04-fresh-context-code-review.md) |
| The request is vague | [Spec to Plan](workflows/01-spec-to-plan.md) |
| The agent added tests, and you do not trust them | [Agent-Generated Test Review](workflows/41-agent-generated-test-review.md) (not used on real work yet) |
| The agent built a web page, and its tests pass | [Blind Press](workflows/06-browser-qa.md) |
| The agent fixed a bug | [Regression-Test-First Bug Fix](workflows/13-regression-test-first-bugfix.md) |
| The check is red, or green for the wrong reason | [CI Red-to-Green Reproducer](workflows/19-ci-red-to-green.md) |
| Several agents work at once | [Parallel Agent Development](workflows/02-parallel-agent-development.md) and [Git Worktree Agent Lanes](workflows/35-git-worktree-agent-lanes.md) |
| You hand off a task or a long session | [Agent Task Contract](workflows/12-agent-task-contract.md) and [Context Compaction and Handoff](workflows/36-context-compaction-handoff.md) |
| You want to install a skill or an MCP server | [MCP and Tool Integration Review](workflows/37-mcp-tool-integration-review.md) |
| You are about to make a repository public | [Secrets and Config Audit](workflows/38-secrets-config-audit.md) |

**Where this comes from.** The first version was generated in about an hour in June 2026. In October, 14 cards were rewritten from real work, with Claude's help, and each of them says what happened. 13 of them count as field-tested, and a new one joined them in December. The other cards are 2 candidates and 25 drafts, and they say so. All of them are in the [catalog](docs/WORKFLOW-CATALOG.md).

## Quick start

1. Pick the workflow that matches your situation.
2. Copy the **Agent brief** into your agent tool.
3. Fill in the bracketed variables.
4. Run the verification steps before merging, deploying, or reporting success.

```text
Goal: Add a workflow card for fresh-context code review.
Scope: README.md, workflows/, templates/, docs/ only.
Non-goals: Do not change CI, repo settings, secrets, or unrelated files.
Verification: Run python3 scripts/lint_repo.py and report the exact output.
Stop conditions: Ask before publishing, deleting files, or changing repository settings.
```

![Demo: pick an agent workflow, copy its brief, run verification, and report evidence](assets/demo-workflow.gif)

The demo uses a synthetic public-safe storyboard to show the core loop: choose a workflow, paste a bounded brief into any agent, require verification evidence, then report files changed and remaining risks.

Start with [`templates/agent-brief.md`](templates/agent-brief.md), then browse the full catalog in [`docs/WORKFLOW-CATALOG.md`](docs/WORKFLOW-CATALOG.md).

## Install as agent skills

The field-tested cards also ship as skills, so your agent can follow a workflow without you pasting it.

The skills come straight from this repository. They are text only, with no scripts and no hooks: your agent reads one when your task matches it, and follows it with the permissions you gave it. Read them before you install them: they are in [`plugin/skills/`](plugin/skills/).

### Claude Code

Inside a session (version 2.1.275 or later):

```text
/plugin install agent-workflows --marketplace Richicinschi/awesome-agent-workflows
```

- **Older versions:** run `/plugin marketplace add Richicinschi/awesome-agent-workflows`, then `/plugin install agent-workflows@awesome-agent-workflows`.
- **Where it goes:** `~/.claude/plugins/`, and two entries in `~/.claude/settings.json`.
- **Use it:** ask in your own words, or name a workflow, for example `/agent-workflows:fresh-context-code-review`.
- **Take it out:** `/plugin uninstall agent-workflows@awesome-agent-workflows`, then `/plugin marketplace remove awesome-agent-workflows`. Claude Code keeps an unused copy in its cache for a while.

### Codex CLI, Copilot CLI, Grok Build, OpenCode, Gemini CLI, Antigravity

These tools all read skills from `~/.agents/skills/`, so one install serves them all. It uses the [GitHub CLI](https://cli.github.com/), version 2.96.0 or later (`gh --version` shows yours). Its `gh skill` command is still a preview:

```bash
gh skill install Richicinschi/awesome-agent-workflows --all --agent universal --scope user
```

- **Which version you get:** the latest [release](https://github.com/Richicinschi/awesome-agent-workflows/releases). `gh skill update --all` brings newer ones, for every skill you installed this way.
- **Where it goes:** one folder per workflow in `~/.agents/skills/`, and a list of them in `~/.agents/.skill-lock.json`.
- **For one project only:** leave out `--scope user` and run it inside the repository. The folders then go into its `.agents/skills/`.
- **If GitHub says "rate limit exceeded":** sign in with `gh auth login` and run it again. Without an account GitHub allows only a few requests an hour.
- **What it reports:** the GitHub CLI tells GitHub, not us, which skills you installed, with a random ID for your computer. `gh config set telemetry disabled` turns that off.
- **Use it:** ask in your own words, or name the workflow: "use the fresh-context-code-review skill on this branch".
- **Take it out:** on macOS and Linux, the line below deletes the folders that came from this repository and no others. For a project install, run it inside the repository with `--scope project`. The list in `~/.agents/.skill-lock.json` keeps the names, which does no harm.

```bash
gh skill list --agent universal --scope user --json path,sourceURL --jq '.[] | select(.sourceURL == "https://github.com/Richicinschi/awesome-agent-workflows") | .path' | while IFS= read -r folder; do rm -r "$folder"; done
```

On Windows, delete the folders by hand: `gh skill list --scope user` shows which ones came from here.

### Without the GitHub CLI

This copies the newest text from the main branch. Nothing updates it later, and you take it out by deleting the folders. **It replaces a skill of yours that has the same name, without asking,** so look into `~/.agents/skills/` first.

```bash
git clone --depth 1 https://github.com/Richicinschi/awesome-agent-workflows
mkdir -p ~/.agents/skills
cp -R awesome-agent-workflows/plugin/skills/* ~/.agents/skills/
```

**What we tried, on 22 December 2026, on Linux:** installing and removing with Claude Code 2.1.355 (as `claude plugin ...` in the terminal, not typed in a session) and with GitHub CLI 2.107.0, each in an empty home folder, and the copy. That the other six tools read `~/.agents/skills/` is what their own documentation says; we have not run them. If one does not find the skills, please [open an issue](https://github.com/Richicinschi/awesome-agent-workflows/issues).

The skills are generated from the cards by `scripts/build_skills.py`, so the cards stay the single source.

## Workflow library

The 14 field-tested cards:

- [Spec → Plan → Implementation](workflows/01-spec-to-plan.md): drill a vague request into a decision-resolved spec before any code.
- [Agent Task Contract and Scope Box](workflows/12-agent-task-contract.md): delegate with goal, scope, non-goals, verification and stop conditions.
- [Parallel Agent Development](workflows/02-parallel-agent-development.md): split work across agents without them colliding.
- [Git Worktree Agent Lanes](workflows/35-git-worktree-agent-lanes.md): one lane per agent, shared surfaces changed only through worktrees.
- [Fresh-Context Code Review](workflows/04-fresh-context-code-review.md): one independent review, handed the raw files instead of the author's summary.
- [Blind Press](workflows/06-browser-qa.md): someone who did not build the page presses everything, before and after the mend.
- [Regression-Test-First Bug Fix](workflows/13-regression-test-first-bugfix.md): prove the test fails before the fix.
- [CI Red-to-Green Reproducer](workflows/19-ci-red-to-green.md): trust counts against a baseline, not the colour of the check.
- [Long-Running Task Checkpoint](workflows/40-long-running-task-checkpoint.md): run long jobs where the logs survive and silence is an alarm.
- [Context Compaction and Handoff](workflows/36-context-compaction-handoff.md): hand off a long session without losing decisions.
- [Agent Memory Hygiene Review](workflows/32-agent-memory-hygiene-review.md): keep agent memory true; archive, never silently delete.
- [MCP and Tool Integration Review](workflows/37-mcp-tool-integration-review.md): scan and review a tool or skill before an agent may load it.
- [Secrets and Config Audit](workflows/38-secrets-config-audit.md): audit the whole git history before a public push.
- [Research Brief](workflows/08-research-brief.md): design the search so it can find what would prove you wrong.

The other cards, with their status, are in the [catalog](docs/WORKFLOW-CATALOG.md). You can search all of them at [richicinschi.github.io/awesome-agent-workflows](https://richicinschi.github.io/awesome-agent-workflows/). Turning a draft into a real card is the most useful contribution: see [CONTRIBUTING](CONTRIBUTING.md). For machine-readable metadata, including each card's status and the evidence that proves it worked (for drafts, the target a rewrite must meet), see [`agent-workflows.json`](agent-workflows.json).

## Tool adapters

Use the same workflows with different agents:

- [Claude Code](docs/tools/claude-code.md)
- [Codex CLI](docs/tools/codex-cli.md)
- [Cursor, now Grok Build](docs/tools/cursor.md)
- [Aider](docs/tools/aider.md)
- [OpenCode](docs/tools/opencode.md)
- [Gemini CLI](docs/tools/gemini-cli.md)
- [GitHub Copilot CLI](docs/tools/copilot-cli.md)
- [Local/self-hosted agents](docs/tools/local-agents.md)
- [LazyMind Skill → Workflow](docs/tools/lazymind.md)
- [Agent tool comparison matrix](docs/tools/comparison-matrix.md)

## Worked examples

- [Fresh-context review catches an unverified PR](examples/fresh-context-review-catches-unverified-pr.md): using a workflow to catch an agent’s unverified completion claim, end to end.
- [Diff review catches agent scope drift](examples/agent-scope-drift-caught-by-diff-review.md): the agent finished the task but also edited unrelated files.
- [Agent claims tests passed without running them](examples/agent-claims-tests-passed.md): the verification gate that turns "tests pass" into evidence.
- [Production database deleted during a code freeze](examples/agent-deletes-production-database.md): the public July 2025 incident, and why a freeze has to be enforced by the tools, not by instructions.

### Field stories

Real incidents from a one-person studio running up to ten coding-agent sessions at once, each with the guardrail that came out of it:

- [A guardrail built for one agent blamed everyone at ten](examples/field-story-one-guardrail-ten-agents.md): why hub-wide checks break under parallel agents, and the recency rule that fixed it.
- [Ways a green test suite proved nothing](examples/field-story-tests-that-cannot-fail.md): code you could delete without a test going red, found by review and not by the suite.
- [When the verification evidence itself was wrong](examples/field-story-verification-evidence-lied.md): pipes that ate exit codes, swallowed summaries, and 17 tests that silently became skips.

## What makes a workflow good?

A good workflow is:

- **portable** — works across tools, not just one vendor;
- **bounded** — says what the agent may and may not touch;
- **observable** — defines evidence before success claims;
- **recoverable** — has stop conditions and rollback steps;
- **short enough to use** — copyable in a real session.

## Contributing

Contributions are welcome. Please add workflows that are practical, tested, and vendor-neutral when possible.

Good contributions include:

- a workflow you have used on a real repo;
- a failure mode and the guardrail that prevented it;
- a reusable agent brief template;
- a launch, QA, review, or debugging checklist;
- a link to a high-quality public resource with a short explanation.

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/curation-policy.md`](docs/curation-policy.md) before opening a PR.

## License

MIT — see [`LICENSE`](LICENSE).

## Disclaimer

This repository is community-maintained and not affiliated with Anthropic, Google, OpenAI, Cursor, xAI, Aider, OpenCode, LangChain, CrewAI, or any other vendor mentioned here.
