# Gemini CLI

Gemini CLI is a terminal-based coding agent. Start it from the repository you want it to work in, give it a bounded brief, and review the resulting diff before accepting the work.

Since June 18, 2026, Gemini CLI no longer serves individual users on the free tier, Google AI Pro or Google AI Ultra: Google moved them to Antigravity CLI. Organizations with Gemini Code Assist Standard or Enterprise, or with Code Assist for GitHub on Google Cloud, can still use it, and so can older paid API or Vertex keys. See the [notice at the top of its README](https://github.com/google-gemini/gemini-cli#readme).

To load the workflows as skills instead of pasting them, see [Install as agent skills](../../README.md#install-as-agent-skills).

## Where to put the brief

1. Install the CLI using the [official installation instructions](https://github.com/google-gemini/gemini-cli).
2. Open a terminal at the target repository root and run `gemini`.
3. Paste the task brief into the interactive prompt. For a longer brief, save it in a repository file and reference that file with Gemini CLI's `@path/to/file` syntax.
4. State the allowed files, non-goals, verification commands, and conditions that require a human decision.

## Best starting workflows

- Use [Agent Task Contract and Scope Box](../../workflows/12-agent-task-contract.md) to define the goal, allowed files, non-goals, and stop conditions before a run.
- Use [Regression-Test-First Bug Fix](../../workflows/13-regression-test-first-bugfix.md) for bug fixes that need a failing test before the implementation.
- Use [MCP and Tool Integration Review](../../workflows/37-mcp-tool-integration-review.md) before enabling unfamiliar tools, skills, or MCP servers.

## Permissions and file access

Gemini CLI can use tools to read and modify workspace files and run shell commands. Treat commands and file edits as real changes to your local checkout: inspect the proposed action and its output rather than assuming the agent is operating in a harmless preview.

- The default approval mode asks before tool actions that modify files or execute shell commands. Keep this mode for ordinary repository work.
- `--approval-mode=plan` starts in read-only plan mode. Use it to inspect a task before allowing edits.
- Avoid `--approval-mode=yolo` for normal contribution work; this mode automatically accepts actions.
- Sandboxing is optional and is disabled by default. Where Docker or another supported sandbox runtime is available, consider starting with `gemini --sandbox` to isolate tool execution.
- Look up `security.folderTrust.enabled` in your settings. Google's [configuration reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md) says folder trust is on by default, while its trusted folders guide says it is off. With it on, review the trust prompt before allowing a repository to load project-specific settings, hooks, skills, or MCP server configuration. Do not trust an unfamiliar checkout automatically.

The exact available tools and approval behavior can vary with the CLI version and local configuration. Check the [tools reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/tools.md), [trusted folders guide](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/trusted-folders.md), and [sandbox guide](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/sandbox.md) for current details.

## Verification

Ask Gemini CLI to report the files it changed and the commands it ran. Then verify the result yourself from a separate terminal prompt:

```bash
git status --short
git diff --check
git diff
```

Run the repository's own test, lint, and type-check commands as well. Do not rely only on the agent's summary or on a command it says it ran.

## Stop conditions

Pause and ask for human approval before the agent:

- reads, prints, copies, or transmits credentials, API keys, tokens, or private customer data;
- runs destructive commands, deletes data, or changes files outside the agreed scope;
- accesses production systems, deploys, publishes packages, or creates public releases;
- changes repository settings, branch protections, secrets, permissions, or CI credentials;
- disables sandboxing or switches to an automatic-approval mode to get around a blocked action.

## Recommended starter brief

```text
Goal: describe one specific change
Allowed files: list explicit paths or directories
Do not: read, print or change secrets; change repository settings, CI credentials, or unrelated files.
Before editing: inspect the relevant code and propose a short plan.
Verification: run the repository's documented tests and report exact commands and results.
Review: show the changed-file list and git diff summary.
Stop and ask before destructive actions, production access, external publication, or expanding scope.
```

## Official references

- [Gemini CLI repository and installation](https://github.com/google-gemini/gemini-cli)
- [Tools reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/tools.md)
- [Trusted folders](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/trusted-folders.md)
- [Sandboxing](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/sandbox.md)
- [Policy engine](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/policy-engine.md)
