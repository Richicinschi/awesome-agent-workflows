# Agent Workflows

Working procedures for people who let coding agents do real work. Each one is a skill: Claude picks it up when your request fits, or you call it by name. It then follows fixed steps, checks the result against a list, and stops where a person has to decide.

They come from a one-person studio that runs up to ten coding-agent sessions at once. Every skill here is marked field-tested: it was written from real use, including what went wrong.

## Try it

After installing, ask in your own words:

- "Another agent wrote this branch. Review it with fresh eyes before I merge it."
- "This bug came back twice. Fix it, and prove the test fails without the fix."
- "I want three agents on this repo at the same time. Split the work so they do not collide."

Or call a skill by name, for example `/agent-workflows:fresh-context-code-review`.

## The skills

| Skill | What it helps with |
| --- | --- |
| `spec-to-plan` | Turn a vague request into an agreed spec, then a plan whose every task has its own check |
| `agent-task-contract` | Write a brief an agent can carry out alone: scope, limits, and what counts as done |
| `parallel-agent-development` | Split work across several agents without them editing the same files |
| `git-worktree-agent-lanes` | Give each agent its own worktree and branch in one repository |
| `fresh-context-code-review` | One review by a reader who never saw the author's reasoning |
| `browser-runtime-qa` | A finished web page pressed by an agent that did not build it, then mended and pressed again |
| `regression-test-first-bugfix` | A test that is red before the fix and green after it |
| `ci-red-to-green` | Reproduce a CI failure, name the cause, and compare the counts with a baseline |
| `long-running-task-checkpoint` | Run long jobs so that they outlive the session, with logs and a clean stop |
| `context-compaction-handoff` | Close a long session so that the next one can go on from files alone |
| `agent-memory-hygiene-review` | Keep the memory files of your project small and true, without losing anything |
| `mcp-tool-integration-review` | Check a tool, plugin or MCP server before an agent may use it |
| `secrets-config-audit` | Look for secrets and private data in a repository and its history before it goes public |
| `research-brief` | Findings with sources that were read, and the gaps named |

## What it runs, sends and fetches

The plugin holds text only: no scripts, no hooks, no MCP server. It has no server of its own and collects no data. What happens is what Claude does when it follows a skill, with the tools and permissions you already allow:

- **Runs:** commands in your project, such as git, your tests, your build and your own long jobs. `mcp-tool-integration-review` may run a security scanner that you have or choose to install, and some scanners offer a paid check: it is yours to choose.
- **Sends:** your own work to your own git server. `context-compaction-handoff` and `git-worktree-agent-lanes` have Claude push branches. The first can also open a pull request and delete merged branches that the session made. `browser-runtime-qa` sends the test form of the page you name, with invented names. Nothing goes to us.
- **Fetches:** `research-brief` reads sources on the web. `mcp-tool-integration-review` reads the code, licence and dates of the tool you are checking. The git skills fetch from your own git server. `browser-runtime-qa` opens the page you name, in a browser tool that you have or choose to install.
- **Your files:** `agent-memory-hygiene-review` and `context-compaction-handoff` change memory and state files in your project that you name. Both say never to read or change Claude's own memory, chat history or profile of you.

The links in the skills lead to the full cards on GitHub, for you to read.

## If something goes wrong

- **A skill does not start:** call it by its full name, `/agent-workflows:` followed by the name in the table.
- **It asks for things your project does not have:** say so. The steps are written to be cut down to your case.
- **Anything else:** [open an issue](https://github.com/Richicinschi/awesome-agent-workflows/issues). For a security problem, follow the [security policy](https://github.com/Richicinschi/awesome-agent-workflows/blob/main/SECURITY.md).

The skills are generated from the cards in [Awesome Agent Workflows](https://github.com/Richicinschi/awesome-agent-workflows), where you also find the stories behind them. This is an independent project, not made or endorsed by Anthropic.

## License

MIT. See [LICENSE](https://github.com/Richicinschi/awesome-agent-workflows/blob/main/LICENSE).
