# Software engineering

## Code structure

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Guard clause | An early return that handles an invalid case first. | Clean up this code | Replace the nested ifs with guard clauses at the top of the function. |
| Pure function | Returns the same output for the same input and has no side effects. | Make it testable | Extract the pricing math into pure functions. Keep database calls in the caller. |
| Single responsibility | Each module has one reason to change. | This file is a mess | Split this class by single responsibility. List each new module and its one job before writing code. |
| Dependency injection | Code receives its dependencies from outside instead of creating them. | Make it more flexible | Use dependency injection for the email client so tests can pass in a fake. |
| Characterization test | A test that pins down current behavior, quirks included, before the code is changed. A snapshot test is a common way to do it. | Refactor without breaking it | Write characterization tests for the current behavior first. Refactor only while they pass. |

## Reliability

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Idempotent | Safe to repeat: a second identical request has no further effect. | Stop the duplicates | Make this webhook handler idempotent, keyed on the event ID. |
| Exponential backoff | Retries with a wait that grows after each failure. | Make it retry | This job floods the payment API when it's down. Add exponential backoff with a random delay, and give up after five minutes. |
| Race condition | A result that depends on which concurrent operation finishes first. | It fails sometimes | Look for race conditions in this checkout flow. Show the order of events that triggers each one. |
| Atomic transaction | A group of writes that all succeed or all roll back. | Keep the data correct | Wrap the order and inventory writes in one atomic transaction. |
| Graceful degradation | A feature keeps working in reduced form when a dependency fails. | Handle errors better | Add graceful degradation: if recommendations take longer than 300 ms, show bestsellers. |

## Performance

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| N+1 query | Code that fetches a list, then goes back to the database separately for each row. | The page is slow | Find the N+1 queries on this page and replace them with a join or a batched load. |
| Time complexity | How running time grows as the input grows. | Make it faster | State the time complexity of this function. Reduce it from quadratic to linear if possible. |
| Memoization | Storing a function's results by input to skip repeated work. | It recalculates too much | Memoize this function by its arguments and cap the cache at 1,000 entries. |
| Cursor pagination | Fetching each page starting from the last item seen. | Handle big lists | Use cursor pagination on created_at and id, 50 items per page. |
| Profiling | Measuring where time and memory are spent. | Optimize this | Show me how to profile this endpoint. Propose fixes only for the three largest costs. |

## Interfaces and data

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| API contract | The agreed inputs, outputs and errors of an endpoint. | Build an API for this | Write the API contract first in OpenAPI: fields, types, status codes and error bodies. |
| Schema validation | Checking data against a declared shape before using it. | Check the input | Add schema validation where requests enter the app. Reject unknown fields and return a clear error. |
| Backward compatible | Existing callers keep working after the change. | Don't break anything | Keep this change backward compatible: add the new field as optional and leave the old one in place. |
| Reversible migration | A versioned schema change that includes the steps to undo it. | Update the database | Write a reversible migration: add the column as nullable, backfill it, then add the constraint. |
| Feature flag | A setting that turns code on for chosen users without a new deploy. | Roll it out safely | Put the new checkout behind a feature flag, off by default, enabled by account ID. |

## Directing the work

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Acceptance criteria | Testable conditions that define finished. | Build a login page | Here are the acceptance criteria. Restate each one as a test before writing code. |
| Minimal reproduction | A bug report stripped to the least code and data needed to trigger the fault. | It's broken | Build a minimal reproduction of this bug. Explain the cause before proposing a fix. |
| Root cause | The earliest fault that produces the failure. | Fix this error | Find the root cause. Trace the null value to where it is first set before you change any code. |
| Minimal diff | A change that touches only the lines the fix requires. | Just fix this one thing | Make a minimal diff: no renames, no reformatting, no unrelated files. |
| Threat model | A list of assets, likely attacks and defenses. | Make it secure | Write a threat model for this upload endpoint: assets, entry points, attacks, mitigations. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Dependency injection | The code has one dependency and no tests that need to replace it. |
| Exponential backoff | The error is permanent, such as a 400 or 401. Retrying won't fix it. |
| Memoization | The function has side effects, or its inputs rarely repeat. |
| Feature flag | The change is small and easy to revert. |
| Threat model | The code is a throwaway script that handles no sensitive data. |
