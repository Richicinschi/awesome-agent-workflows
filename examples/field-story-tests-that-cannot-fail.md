# Field Story: Ways a Green Test Suite Proved Nothing

> **Field-tested.** Observed in July 2026 in a studio where coding agents write most of the code: one feature branch (XP, streaks and progress for a TypeScript learning app), plus one case from a separate Python repository.

## What the work was

Implement a gamification feature with tests, and report when the suite was green.

## What went wrong

The suite was green, and four pieces of the code could be deleted without a single test going red:

1. **The review points in a total.** Removing `+ reviewXp` left the suite green. No test ever set that value above zero and then read the total.
2. **The streak points in the same total.** Removing `+ streakXp` left it green too. No test had that value above zero at all.
3. **A missing clamp nobody would notice.** Deleting `Math.max(0, totalXp)` left all 14 tests green, while the progress bar would show -20%. The test for negative XP checked only the level, one field of the result.
4. **A guard its input could never reach.** A `Math.max(1, ...)` floor on a value whose smallest possible non-zero input was 1.83. Without the floor all 26 tests stayed green, and the comment on its test described an input the code could not produce.

Two more were stopped before they reached the suite:

- **A comparison of two identical inputs.** The plan asked for a test that you get the same points with hints as without. The function had no input for hints, so both calls would have been the same call. A review of the plan caught it, and the test was written one layer up, where hints exist.
- **A type cast in a test helper.** The plan's helper ended in `as UserProgress`. The agent that wrote the tests tried it: with the cast, a field could be renamed from `xp` to `totalXp`, everything compiled and all 9 tests passed. Without the cast it was a compile error. The cast was left out.

The same shape showed up in an unrelated Python repository: **1,029 green tests over a broken engine.** Production data loaded timestamps in milliseconds, while every test fixture built its time grid in nanoseconds. A raw integer comparison was off by a factor of a million, and three parts of the engine were broken for three weeks: two never fired, and the third stopped with an error that named the wrong cause. The tests passed because the fixtures never once used the unit production uses.

## What evidence revealed the issue

The suite found none of the four. Reviewers did, by deleting one line of production code and looking whether a test went red. After the repair the same deletions were made again: the clamp and both terms of the total each turned a test red. The floor was dead code, so it was removed.

The Python case was caught by asking an old, recorded result to reproduce exactly. It did not, and the gap led to the unit mismatch. The fix brought the recorded result back.

## Guardrail that would have prevented it

- **Mutate before you trust.** For each new test, delete or change the line it claims to protect and confirm that test fails. An assertion you have only ever seen pass is a hypothesis, not a test.
- **Never edit expected values to match new behaviour.** Re-derive what the test should assert. Editing the numbers is how a suite quietly stops testing anything.
- **Be most suspicious of** casts in test helpers, assertions that check one field of a larger shape, totals built from several inputs, and fixtures whose data type differs from production's.
- **Keep one recorded result that must still reproduce.** It catches whole classes of bugs that unit tests share a blind spot with.
- **Make the human gate explicit.** An agent's "tests added, all green" is a claim about the suite, not about the behaviour.

## Related workflow cards

- [Agent-Generated Test Review](../workflows/41-agent-generated-test-review.md)
- [Regression-Test-First Bug Fix](../workflows/13-regression-test-first-bugfix.md)
- [Fresh-Context Code Review](../workflows/04-fresh-context-code-review.md)

## Correction

Until December 2026 this page counted eight cases. We went back to the review records of that branch, and two of the eight did not hold:

- **A migration test whose fixture named exercises that do not exist.** It expected 20 points and would have read 0, so it would have failed at once. It was never a green test.
- **A test re-aimed by editing its expected numbers.** That was a risk somebody noted. That test was rewritten properly instead.

Two more had been stopped before they reached the suite, and the page now says so. These are the cases this page tells, not a count of everything found on that branch.

## Lesson

A test suite can be green because it cannot fail. So passing tests alone are not evidence that the agent built the right thing. Proof that a test can go red is.
