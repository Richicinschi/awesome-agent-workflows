# Cursor, now Grok Build

Cursor is now called Grok Build, and its old documentation address leads to the new one (checked on 22 December 2026).

Paste the workflow into the chat or agent instruction, then pin relevant files before execution.

To load the workflows as skills instead of pasting them, see [Install as agent skills](../../README.md#install-as-agent-skills).

## Best starting workflows

- Use for codebase-aware edits and review passes.
- Keep accepted files small and inspect generated changes.
- Pair with Fresh-Context Code Review for PRs.

## Gotchas

- IDE state can hide untracked files or unsaved buffers.
- Agent edits may be broader than the prompt suggests.

## Recommended starter brief

```text
Use the selected workflow exactly. Stay within the allowed files. Record evidence from commands or files. Stop if the task needs secrets, production access, destructive commands, or a wider scope.
```

## Official reference

- [Grok Build official docs](https://docs.grok.com/build)
