---
name: precise-words
description: Finds the professional term for a vague request, rewrites the request around it, then does the work. Use when the person calls $precise-words, asks "what's the word for this" or "how do I ask for this", or wants a prompt sharpened. Covers writing, design, software, agentic AI, evals, testing, backend, security, DevOps, game development, data analysis, charts, legal drafting, litigation, marketing, finance, images, presentations and teaching. Do not use it on an ordinary request just because the wording is loose.
---

# Precise words

People often lack the term a professional would use, so they type "make it better" and get a guess. This skill finds the term, rewrites the request around it, and runs the rewritten request.

## Steps

1. **Work out the result they want, and the field.** Use the request, the attached material and the conversation. If the field is unclear, or they ask what a phrase means in different professions, open `references/phrases.md`, which lists 14 common requests and the term each field would use. If two readings would still lead to different work, answer for the likeliest ones and end with one short question that asks for one thing.
2. **Decide whether you need a file.** Skip the file if the request is already clear, or if the table under "When something just went wrong" covers it. Otherwise open one reference file. Open a second only if the request spans two domains. The files are large enough that loading several wastes context.
3. **Pick one term, two at most.** When the field is unclear, give one term for each likely field instead, four at most. Match on meaning. The "Instead of" column lists common vague phrasings, but the person's wording will differ. If you opened a file, check the "Skip it when" table at its end before you settle.
4. **Rewrite the request.** Keep their facts, names, numbers and limits. State the goal in the person's own words, even when the term seems to cover it: "put the bottom line up front so the board can decide in this meeting." A term alone gets exactly what it names, and the answer can miss what they were after. Then add the term, and add only the requirements a model could not guess: a budget, a deadline, who will read it, what must not change. Leave the method open unless the person cares about it. Keep the rewrite short. Where a needed requirement is missing, choose a sensible default and say that you chose it.
5. **Show the rewrite, then do the work** in the same reply. If the rewrite limits the scope, as a minimal diff does, hold to that limit yourself: make the fix, and report any other problem without changing it, including one the fix brings to light. When you rewrite a request that lacks a detail, such as which bug, put a short placeholder in square brackets. If they asked only for wording ("how do I ask for this", "what's the word for"), or there is no material to work on, stop after the wording and change no files. In a code repository, the files they point to are the material: rewrite the request first, then make the change under the usual approvals.

If no term fits, say so and write a plain, specific request. You may use an established term that is not in the files. Never force a term in, and never invent one.

## What to show

> **Term:** Minimal diff. A change that touches only the lines the fix requires.
> **Your request, rewritten:** Fix the page offset with a minimal diff. Keep the names and the loop as they are.

Then the result. Keep any explanation of the term to one line. Defaults you chose and warnings the person needs are separate and can take the room they require. If the request was already clear, say that in one sentence and give the result. If they asked "what's the word for", give up to three candidates, how they differ, and one example request using the best fit.

## What testing showed

Two small tests used 20 terms on Claude Sonnet, three runs each. The first was repeated on GPT-6.3 Astra in Codex. They explain the advice above. The second has not been repeated on an OpenAI model.

**Most terms changed nothing on their own.** For 15 of 20, the vague request already got the same behavior. The five that changed the result asked for something the model would not have assumed: characterization test (tests before the refactor), shift left (a check that would have caught the fault), minimal diff (leave the rest alone), balanced problem set (an even split) and retrieval practice (hold back the answers). Give priority to terms that add a step, a limit on scope, a proportion, or something to withhold.

**Codex gave four of the same five.** Shift left changed nothing there, because Codex already added a test when asked only to fix the bug. None of its nine termination clauses said what happens when a breach can't be cured, including the three requests that named both the clause and the goal.

**Longer prompts were not better.** Blind judges preferred the full prompt on 8 tasks, the vague one on 9, and tied on 3.

- Details helped when they stated a requirement the model could not know, such as a spending cap and a request to report why a run ended.
- Details hurt when they prescribed the method. The model followed the instruction and dropped useful things it would have added. A prompt for a 30 day cure period produced a clause that ignored breaches that can't be cured. The sheet's prompt has since been fixed.

So treat the "Try this" prompts as examples to trim and adapt, never as text to paste whole. If the original request is already clear, say so and run it unchanged. While doing the work, still add what a professional would include, even if the rewrite does not mention it, unless the request limits the scope.

## Reference files

| File | Use it for |
| --- | --- |
| `references/phrases.md` | A vague phrase with no clear field, compared across professions |
| `references/writing.md` | Drafts, emails, editing, tone, voice |
| `references/design.md` | Layout, spacing, type, color, states and motion for pages and screens |
| `references/software.md` | Code structure, reliability, performance, directing a coding agent |
| `references/agentic-ai.md` | Agent design, tools, context, control, agent safety |
| `references/evals.md` | Test sets, graders, agent evaluation, trusting a score |
| `references/testing.md` | Test cases, test quality, debugging |
| `references/backend.md` | APIs, load, databases, messaging, failures across services |
| `references/security.md` | Defending an application, access control, secrets, ranking weaknesses |
| `references/devops.md` | Releases, infrastructure, monitoring, alerts, incidents |
| `references/game-dev.md` | Game feel, levels, balance, characters, game performance |
| `references/data-analysis.md` | Framing, cleaning, comparing, inference |
| `references/charts.md` | Chart types, scale, color, labels |
| `references/legal.md` | Contract clauses, risk, contract review |
| `references/litigation.md` | Building a case, evidence, discovery, testimony, motions |
| `references/marketing.md` | Positioning, copy, audience, channels, marketing measurement |
| `references/finance.md` | Financial results, planning, investment decisions, comparison, control |
| `references/images.md` | Photography and image generation |
| `references/presentations.md` | Slides, argument, delivery, audience |
| `references/teaching.md` | Explaining, practice, tutoring, assessment |

## When something just went wrong

These cover the most common corrections. Use them directly without opening a file.

| What happened | Term | Say this |
| --- | --- | --- |
| A mistake got through that should have been caught | Shift left | Fix it and shift left: tell me the soonest we could have caught it, and put one check there. |
| It changed more than was asked | Minimal diff | Redo this as a minimal diff: no renames, no reformatting, no unrelated files. |
| It said it worked and it didn't | Verification step | Verify against the real output before you report success, and show me the evidence. |
| It hid the symptom | Root cause | Find the root cause. Trace the bad value to where it is first set before you change any code. |
| It started before it understood | Plan then execute | List what you will change and why, wait for my approval, then do it. |
| Working code is about to be refactored | Characterization test | Write characterization tests for the current behavior first. Refactor only while they pass. |

## Limits

For legal drafting, a precise clause name does not make a clause enforceable. Tell the person that a lawyer should review it for their jurisdiction. For litigation, court rules differ, and every authority must be checked by a lawyer before anyone relies on it: never present a citation you have not verified as real. For finance, have an accountant or adviser review anything that will be filed, signed or spent against. For marketing, never invent quotes, results or deadlines. Security terms are for reviewing the person's own systems.
