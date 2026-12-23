# GitHub Copilot CLI

GitHub Copilot CLI is a terminal-based coding agent for asking questions, planning changes, editing files, running commands, and interacting with GitHub. Start it from the repository you want it to work in, give it a bounded brief, and inspect the resulting diff and command output yourself.

## Where to put the brief

1. Install Copilot CLI using the [official installation instructions](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli). The npm package requires Node.js 22 or later.
2. Open a terminal at the root of the repository you want it to work in and run `copilot`.
3. If prompted, confirm that you trust the current directory only after checking its contents and project configuration. Sign in with `/login` if required.
4. Paste the task brief into the interactive prompt. For a multi-step task, start in plan mode (press `Shift+Tab` to cycle modes, or use `/plan`), review the plan, and then switch to execution when the scope is clear.
5. Include the goal, allowed paths, non-goals, verification commands, and stop conditions. Ask Copilot to list its intended changes before it edits files.

For a one-shot prompt, use `copilot -p "your bounded task"`. Review the command's permission behavior before using programmatic mode for changes.

## Best starting workflows

- Use [Agent Task Contract and Scope Box](../../workflows/12-agent-task-contract.md) to define the goal, allowed files, non-goals, verification, and stop conditions.
- Use [Regression-Test-First Bug Fix](../../workflows/13-regression-test-first-bugfix.md) for bug fixes that should begin with a failing regression test.
- Use [MCP and Tool Integration Review](../../workflows/37-mcp-tool-integration-review.md) before enabling unfamiliar MCP servers, tools, hooks, or project configuration.

## Permissions and file access

Copilot CLI can inspect files in the working directory, modify files, and run shell commands. It can also use enabled GitHub tools to interact with GitHub. Treat these as real operations under the permissions of your local account.

- Start with manual approval: inside an interactive session, use `/permissions manual`. Review each tool request and approve only the specific action needed.
- Copilot asks for approval when a tool request is not already allowed. Depending on the prompt, you may be able to allow it once, for the current location, or persistently. Prefer one-time approval for contribution work.
- Plan mode lets Copilot inspect and plan while blocking changes to project files. Use it before granting edit or execution access.
- Do not enable blanket approval options such as `--allow-all`, `--allow-all-tools`, or `/yolo` for routine repository work. These can allow commands to run and files to change without individual approval.
- Local sandboxing can restrict filesystem, network, and system access. Enable it inside a session with `/sandbox enable` where supported. Check the sandbox status and behavior for your operating system before relying on it.
- Directory trust is separate from permissions and sandboxing. Only trust a repository after reviewing its contents and configuration; trusted project configuration can include MCP servers, hooks, and other executable integrations.
- Organization or enterprise policy can disable Copilot CLI or restrict features. Follow the policy configured for your account.

Permission flags, defaults, and available tools can change between CLI releases. Check the current [Copilot CLI configuration guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli), [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), and [security considerations](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli#security-considerations) before changing approval settings.

## Verification

Ask Copilot to report every file it changed and every command it ran. Then verify the result independently from your terminal:

```bash
git status --short
git diff --check
git diff
```

Run the repository's own tests, lint, type checks, and build commands. For GitHub changes, inspect the branch, commits, and pull request on GitHub rather than relying only on the agent's summary. Do not treat a successful command or a green check as proof that the change is correct without reviewing what it tested.

## Stop conditions

Pause and make the decision yourself before Copilot:

- reads, prints, copies, or transmits credentials, API keys, tokens, private customer data, or other secrets;
- runs destructive commands, deletes data, changes files outside the agreed scope, or rewrites Git history;
- accesses production systems, deploys, publishes packages, or creates public releases;
- creates, approves, merges, or closes pull requests, or changes repository settings, branch protections, secrets, permissions, or CI credentials;
- installs or enables an unfamiliar MCP server, hook, extension, or project-level executable configuration;
- switches to blanket approval or disables a security control to get around a blocked action.

## Recommended starter brief

```text
Goal: describe one specific change.
Allowed files: list explicit paths or directories.
Do not: change secrets, repository settings, CI credentials, or unrelated files.
Before editing: inspect the relevant files and propose a short plan.
Permissions: use manual approval; ask before any command with side effects.
Verification: run the documented tests and report exact commands and results.
Review: show the changed-file list and git diff.
Stop and ask before destructive actions, production access, external publication, or expanding scope.
```

## Official references

- [GitHub Copilot CLI overview](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
- [Install Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)
- [Configure Copilot CLI permissions](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli)
- [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- [Using Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview)
