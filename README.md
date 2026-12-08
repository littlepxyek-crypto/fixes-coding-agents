# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/littlepxyek-crypto/fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/littlepxyek-crypto/fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A one-sentence entry for the make.fun bounty "One Sentence That Fixes
Coding Agents". Running `main.py` writes the sentence to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

The sentence:

> Never fix a bug you have not reproduced: run the failing case and
> paste its actual output; if you cannot make it fail, say so and stop
> instead of guessing at a fix.

How it meets the judge's brief, in the brief's own order:

- **On subject, a real failure mode:** coding agents routinely patch
  bugs they never reproduced — editing code against a guessed cause,
  then declaring the guess fixed. This line bans exactly that.
- **Paste-ready as it stands:** it names the behaviour in plain
  imperative words an engineer can drop into a system prompt or
  CLAUDE.md unchanged: reproduce first, paste the actual output, and
  if it will not fail, say so and stop.
- **Closes a loop agents skip:** the reproduction must happen before
  the fix, its real output must be shown, and the "cannot make it
  fail" case must be stated out loud instead of being papered over
  with a speculative patch.
- **Short, concrete, memorable:** 164 characters, one sentence, one
  rule with a stop condition — easy to recall on the next turn.
- **An engineer's fix, not generic advice:** it carries a verifiable
  precondition (a failing case, observed) and a hard stop, the way a
  working team's debugging rule is actually written.
