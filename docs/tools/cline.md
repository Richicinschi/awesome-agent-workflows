# Cline

Cline is an AI coding agent available in the terminal, VS Code, JetBrains, and desktop. This adapter focuses on the **Cline CLI** because it fits the repository's terminal-first workflows and can run interactively or in headless scripts.

## Where to put the brief

Install the CLI with the command documented by Cline:

```bash
npm install -g cline
cline auth
```

Run `cline` from the repository you want it to work in. It opens the interactive terminal UI. You can also start a task with a prompt:

```bash
cline -i "Inspect this repository and propose a bounded implementation plan."
```

For a one-shot task, pass the prompt directly:

```bash
cline --plan "Inspect the authentication flow. Do not edit files; report risks and a test plan."
```

Put the full brief in the prompt, or paste it into the interactive session. Include the goal, allowed paths, non-goals, expected evidence, and stop conditions. Use an explicit working directory with `--cwd <path>` when you are not already in the target repository.

## Best starting workflows

- [Agent Task Contract and Scope Box](../../workflows/12-agent-task-contract.md): give Cline a precise goal, allowed paths, non-goals, verification steps, and stop conditions before implementation.
- [Regression-Test-First Bug Fix](../../workflows/13-regression-test-first-bugfix.md): ask Cline to reproduce the bug with a failing test before changing production code, then rerun the focused and full test suites.
- [Fresh-Context Code Review](../../workflows/04-fresh-context-code-review.md): start a separate review session with the diff and relevant files, not the implementation agent's summary. Ask for findings with file and line references.

## Permissions and file access

Cline can inspect and search the workspace, edit files, and run terminal commands. Available tools and approval behavior depend on the Cline surface, mode, provider, and configuration.

**Check the mode before giving it a task.** The CLI has different defaults for interactive and one-shot use:

- Interactive TUI: `cline` or `cline -i` opens a session with a Plan/Act toggle and tool-approval prompts.
- Plan mode: `cline --plan "…"` asks Cline to inspect and plan without offering file-edit tools.
- Approval prompts for a one-shot task: `cline --auto-approve false "…"` runs in Act mode with approval prompts.
- One-shot prompts run in yolo mode by default. Do not assume a bare `cline "…"` invocation will pause before tool use.
- `--yolo` explicitly skips tool approval prompts and is intended only for environments where unattended changes are acceptable.

For shared or sensitive repositories, start in Plan mode. Review the proposed plan, then switch to Act mode only after you approve the scope. Keep command and file-edit approvals enabled unless the workspace is isolated and disposable. The CLI does not provide a built-in shell-command allow/deny list; if you need to block specific commands, configure a Cline `PreToolUse` hook. Do not put secrets in prompts or ask the agent to print environment variables.

Useful CLI options include:

| Option | Purpose |
| --- | --- |
| `--plan` / `-p` | Start in Plan mode. |
| `--auto-approve false` | Require approval for tool use in a one-shot Act-mode task. |
| `--cwd <path>` / `-c` | Set the working directory. |
| `--json` | Emit JSON events for scripting and downstream processing. |
| `--timeout <seconds>` / `-t` | Set a run timeout. |
| `--help` | Show the options supported by the installed version. |

Check `cline --help` before relying on a flag in automation; CLI options and defaults can change.

## Verification

Do not use Cline's completion message as proof that the task is correct. Verify the result outside the agent:

1. Inspect `git status --short` and `git diff --check`.
2. Read the complete diff and confirm every changed path is in scope.
3. Run the focused test or reproduction command yourself, then the repository's required test and lint commands.
4. Check the exit codes and output. If the task changes behavior, inspect the relevant tests and add a regression test where appropriate.
5. For this repository, run `python3 scripts/lint_repo.py` before opening a PR.

If Cline reports that a command passed, rerun it in your own terminal or CI and retain the actual output.

## Stop conditions

Tell Cline to stop and ask before it:

- accesses, displays, copies, or changes secrets, credentials, or production data;
- runs destructive commands, deletes files, resets Git state, or rewrites history;
- changes deployment, billing, access-control, repository, or production settings;
- installs dependencies or changes lockfiles outside the agreed scope;
- expands the task into unrelated refactors or cannot reproduce the reported failure;
- encounters a failing test it cannot explain or verify.

Do not enable yolo mode to bypass these boundaries. If a task needs elevated access, handle that approval yourself outside the agent.

## Recommended starter brief

```text
Goal: [one observable outcome]

Repository: Work only in the current repository.
Allowed paths: [explicit paths]
Non-goals: Do not modify unrelated files, dependencies, CI, secrets, or deployment settings.

First, inspect the relevant code and tests. In Plan mode, report:
- the likely cause or implementation approach;
- the files you expect to change;
- the tests and verification commands.

Wait for my approval before editing. In Act mode, make the smallest change that meets the goal. Add or update tests. Do not run destructive commands or access secrets.

Before finishing, show:
- changed files and a concise diff summary;
- exact verification commands and their exit codes;
- tests not run and remaining risks.

Stop and ask if the task requires broader access or scope.
```

## Official references

- [Cline CLI overview](https://docs.cline.bot/cli/overview)
- [Cline CLI reference](https://docs.cline.bot/cli/cli-reference)
- [Cline tool reference](https://docs.cline.bot/tools-reference/all-cline-tools)
- [Cline CLI source and installation instructions](https://github.com/cline/cline/tree/main/apps/cli)
