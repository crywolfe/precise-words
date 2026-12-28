# Agentic AI

## Architecture

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Workflow | Model and tool calls follow steps fixed in code; in an agent, the model picks the steps. | Automate this | Build this as a workflow with five fixed steps. Call a model only where the input is free text. |
| Prompt chain | A fixed sequence of model calls, each using the previous output. | Do it all in one go | Split this into a prompt chain: outline, check the outline against the requirements, draft. Stop if the check fails. |
| Routing | Classifying an input, then sending it to a specialized prompt, model or tool. | Handle every kind of request | Add routing: classify each ticket as billing, technical or other, and send each class to its own prompt. |
| Orchestrator and workers | One model divides the work at run time, delegates it and combines the results. | Use multiple agents | Use an orchestrator and workers: one worker per repository, each returning a 200 word summary. |
| Evaluator optimizer loop | One model drafts, another critiques, and the cycle repeats. | Make it improve its own work | Use an evaluator optimizer loop: score each draft against these four criteria, revise, three rounds maximum. |

## Tools

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Tool schema | The name, description and typed parameters the model sees for a tool. | Give it access to our API | Write a tool schema for order lookup: name, when to use it, typed parameters, one example call. |
| Minimal tool set | A small group of tools whose purposes don't overlap. | It picks the wrong tool | Reduce this to a minimal tool set. List each pair that overlaps, then merge or remove one. |
| Structured output | A response constrained to a declared format, such as a JSON Schema. | Make the output usable | Return structured output that matches this JSON Schema. Use null for any value the source doesn't contain. |
| Actionable tool error | An error message that tells the agent how to correct its call. | It keeps failing | Rewrite these as actionable tool errors: what was wrong, the accepted format, what to try next. |
| Dry run | Showing what an action would do without doing it. | Be careful | Make dry run the default for every tool that writes data. Execute only when an explicit flag is passed. |

## Context and memory

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Context engineering | Deciding what information the model sees at each step. | Give it all the information | Do a context engineering review: list everything in the window, its token count and whether the next step needs it. |
| Compaction | Summarizing a long session and continuing from the summary. | It forgets things in long sessions | Add compaction at 80% of the window: keep decisions, open bugs and file paths; drop raw tool output. |
| Just in time retrieval | The agent keeps a list of where things are and loads each one only when needed. | Don't load everything | Use just in time retrieval: pass file paths and let the agent open a file when a step requires it. |
| Structured notes | Notes saved outside the context window and read back later. | Remember this for next time | Keep structured notes in progress.md: done, decided, blocked, next. Read them at the start of each session. |
| Subagent | A separate agent with its own context window that returns a condensed result. | The research fills up the session | Send the log search to a subagent. Have it return only the relevant lines and their file paths. |

## Control

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Stop condition | A rule that ends the run. | It runs forever | Set three stop conditions: tests pass, 20 steps taken or $2 spent. Report which one ended the run. |
| Human approval gate | A pause before an action until a person approves it. | Check with me first | Add a human approval gate before any email, payment or deletion. Show the exact action to be taken. |
| Plan then execute | Writing the full plan before taking any action. | It starts before it understands | Plan then execute: list the files you will change and why, wait for my approval, then edit. |
| Verification step | Checking the result against real evidence, such as a test run or the saved file. | Make sure it worked | Add a verification step: query the database for the new record before reporting success. |
| Shift left | Testing and reviewing earlier in the work, when a fault costs less to fix. | Stop making this mistake | Accounting found this before we did. Fix it and shift left: tell me the soonest we could have caught it, and put one check there. |

## Safety

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Least privilege | Granting only the access the task requires. | Limit what it can do | Apply least privilege: read access to the products table only, using the signed in user's identity. |
| Sandbox | An isolated environment that limits what code can reach. | Let it run code safely | Run generated code in a sandbox with no network and write access to one folder. |
| Indirect prompt injection | Instructions hidden in content the agent reads that change its behavior. | Don't let it get tricked | Test our email agent for indirect prompt injection: put conflicting instructions in 10 sample messages and report which ones it followed. |
| Excessive agency | More functions, permissions or autonomy than the task needs. | Is this agent too powerful? | Review this agent for excessive agency. For each tool, list its functions, permissions and approval rule, and flag what to remove. |
| Audit trail | A time ordered record of every action, input and approval. | What did it do? | Log an audit trail: time, tool, arguments, result and who approved the action. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Orchestrator and workers | One model with good tools can finish the task. Extra agents add cost and handoff errors. |
| Evaluator optimizer loop | You have no clear criteria for the evaluator to apply. |
| Human approval gate | The action is easy to undo. Frequent prompts teach people to approve without reading. |
| Compaction | The session is short, or the exact wording of earlier text matters. |
| Shift left | The check would slow down every change to prevent a rare, harmless fault. |
