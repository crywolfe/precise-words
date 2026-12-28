# Precise words

A skill for Claude and Codex. Give it a vague request. It finds the term a professional would use, rewrites the request around that term, and does the work.

You type:

> /precise-words my agent keeps rewriting half the file when i ask for one little fix. how do i ask for this

It names the term and rewrites the request:

> **Term:** Minimal diff. A change that touches only the lines the fix requires.
> **Your request, rewritten:** Fix [the bug] with a minimal diff: no renames, no reformatting, no unrelated files or lines. If you think something else needs changing, tell me instead of changing it.

It covers 450 terms in 18 subjects, including writing, design, software, AI agents, evals, legal drafting, litigation, marketing and finance. You can search the same terms at [gerrywolfe.com/precise-words](https://gerrywolfe.com/precise-words/).

## Install

**Claude Code**

```
/plugin marketplace add crywolfe/precise-words
/plugin install precise-words@precise-words
```

**Claude app**

[Download the skill](https://gerrywolfe.com/precise-words/precise-words.zip) and add the file where you manage skills. Then type `/precise-words` before a request.

**Codex**

Copy `codex/precise-words` into `.agents/skills` in your home folder. Then type `$precise-words` before a request.

**ChatGPT**

[Download the Codex version](https://gerrywolfe.com/precise-words/precise-words-codex.zip), open Plugins, then Skills, and upload the file.

## What is here

| Folder | Contents |
| --- | --- |
| `skills/precise-words` | The skill for Claude |
| `codex/precise-words` | The skill for Codex and ChatGPT. The reference files are the same. |
| `evals` | 12 eval cases for the Claude skill, with the commands to run them |
| `tests/wording_test.py` | Runs 20 tasks in Codex with a vague request and with the professional term |
| `tests/results` | Every answer from the Codex run on GPT-6.3 Astra |

## Test results

**Does the term change the answer?** I ran 20 tasks on Claude Sonnet, three times each, with a vague request and with the professional term. For 15 terms the vague request already worked. For the other five, the term changed the answer: characterization test, shift left, minimal diff, balanced problem set and retrieval practice. You can [read Claude's answers](https://gerrywolfe.com/precise-words/#answers).

I then ran the same tasks in Codex on GPT-6.3 Astra. The term changed the answer for four of those five. Shift left made no difference, because Codex already added a test when the request said only "fix this." The [Codex answers](tests/results) are here.

**Does naming the clause cover everything?** I asked Claude for a termination clause that was "fairer to the party in breach," and all three answers covered a breach that can't be cured. When I named a notice and cure period, all three left that out. Codex left it out all nine times, including three requests that named both the clause and the goal. If a clause has to cover something, say so.

**Does the skill do its job?** The first version passed 17 of 21 eval runs. After three fixes it passed all 21. Claude without the skill passed 11. Claude alone got the contract clause, the code fix and the bank reconciliation right every time. It lost points for things like not naming the term.

These were small tests, three runs each. Claude wrote the tasks and the scoring rules. Separate Claude agents ran the Claude tests, and I ran the Codex test. The skill evals ran only on Claude Sonnet. The evals have not yet been run with `claude plugin eval`. The Codex version of the skill loads without errors, and its answers have not been tested.

## Run the wording test on Codex

You need the Codex CLI, signed in, and Python 3.8 or later.

```
python3 tests/wording_test.py --check    # one short run
python3 tests/wording_test.py --quick    # 24 runs
python3 tests/wording_test.py            # all 126 runs
```

Each run is a real call on your account. Add `--model` to test a different model.

## Limits

A precise clause name does not make a clause enforceable. Have a lawyer review legal drafting, and check every citation. Have an accountant or adviser review financial results before you act on them. Most definitions come from general knowledge, and usage varies between teams.

## Credit

[Say This](https://saythis.dev/) teaches phrases for coding agents. It gave me the idea of testing each term with and without the phrase, and of saying when to skip one.

## License

[MIT](LICENSE). You can use, change and share this, as long as you keep the copyright notice.

Made by [Gerry Wolfe](https://gerrywolfe.com).
