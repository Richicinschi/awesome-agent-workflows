# v0.5.0 — The plugin stands on its own

The skills plugin gets ready for Anthropic's plugin directory.

Highlights:

- The plugin now holds the 14 field-tested workflows only. [Agent-Generated Test Review](../../workflows/41-agent-generated-test-review.md) is still a candidate, so its skill leaves the plugin until it has been used on real work. The card stays in the library.
- The plugin folder has its own README, which says what each skill is for and what it runs, sends and fetches, and its own licence file and icon.
- A skill that builds on another one names that skill instead of a web page.
- [Context Compaction and Handoff](../../workflows/36-context-compaction-handoff.md) no longer archives chat transcripts, and [Agent Memory Hygiene Review](../../workflows/32-agent-memory-hygiene-review.md) says that it works only on memory files in your project, never on the assistant's own memory.
- The lint holds the plugin's README to the skills it ships, and allows no web link in a skill but the links to a card's story.
