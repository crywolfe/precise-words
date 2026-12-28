# Testing and debugging

## Choosing cases

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Boundary value | An input at a limit or right next to it. | Add some tests | Test the boundary values for a limit of 100: 0, 1, 99, 100 and 101. |
| Equivalence class | A group of inputs the code should treat the same way. | Test every input | Divide the inputs into equivalence classes and write one test per class. |
| Property based test | Generated inputs check a rule that must always hold. | Test it with random data | Write a property based test: decoding an encoded value always returns the original. |
| Parameterized test | One test body run over a table of cases. | These tests are repetitive | Merge these eight tests into one parameterized test with a named row for each case. |
| Negative test | Confirms that invalid input is rejected correctly. | Test what happens when it goes wrong | Add negative tests for an expired token, a missing field and a wrong type. Assert the exact error code. |

## Isolation and test data

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Test double | A replacement for a real dependency, such as a stub, mock or fake. | Don't call the real service | Replace the payment service with a test double that can return approved, declined and timeout. |
| Fixture | Known data or state set up before a test. | Set up the test data | Create a fixture with one admin, one member and one suspended account, reset for each test. |
| Test data factory | A function that builds valid objects with defaults you can override. | The setup is too long | Write a test data factory for orders so each test sets only the field it checks. |
| Frozen clock | Test time fixed at a chosen moment. | It fails on some dates | Use a frozen clock to run these tests at 11:59 PM on February 29, 2028. |
| Hermetic test | A test that depends on nothing outside itself. | It only passes on my machine | Make these tests hermetic: no network, no shared database, no dependence on run order. |

## Levels of test

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Integration test | Checks that real components work together. | Test how the pieces fit | Write an integration test for the order repository against a real Postgres container. |
| Contract test | Checks that a caller and a service agree on the request and response format. | The other team keeps breaking us | Write a contract test for the fields we read from the inventory API and run it in their pipeline. |
| End to end test | Exercises the full system the way a user would. | Test the whole thing | Write one end to end test for the purchase path: search, add to cart, pay, see the confirmation. |
| Smoke test | A short check that the main functions work after a build or deploy. | Is it up? | Write a smoke test that finishes in 60 seconds: load the home page, sign in, read one record. |
| Snapshot test | Compares output with a saved copy. | Tell me if the output changes | Add a snapshot test for the rendered invoice. Mask dates and IDs so they don't cause failures. |

## Quality of the tests

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Flaky test | Passes and fails with no change to the code. | Tests fail randomly | Find the flaky tests: run the suite 50 times, then list each failure rate and likely cause. Don't add retries. |
| Mutation testing | Inserting small faults to see whether the tests catch them. | Are our tests any good? | Run mutation testing on the billing module. List the surviving mutants and write tests that catch them. |
| Branch coverage | The share of decision outcomes the tests execute. | Get the coverage up | Report branch coverage for the payment code and rank the untested branches by risk. |
| Arrange, act, assert | A test in three parts: setup, one action, checks. | These tests are hard to read | Restructure these tests as arrange, act, assert, with one action in each test. |
| Regression test | Fails on the original bug and passes once it is fixed. | Make sure it doesn't come back | Write a regression test that fails on the current code. Then fix the bug. |

## Finding the fault

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Git bisect | A binary search through commits for the one that introduced a fault. | It used to work | Write a script for git bisect that exits nonzero when this bug appears. Start from tag v2.3. |
| Stack trace | The list of function calls active when the failure occurred. | Here's the error | Read this stack trace. Identify the first frame in our code and the state that would cause the failure. |
| Conditional breakpoint | Pauses execution only when an expression is true. | It breaks on one record | Give me a conditional breakpoint for order ID 4471 and list the variables to inspect there. |
| Delta debugging | Repeatedly cutting a failing input to the smallest part that still fails. | This file crashes it | Use delta debugging on this 10,000 line file and return the smallest input that still crashes the parser. |
| Fault isolation | Testing components separately to find the one at fault. | Where is the problem? | Do fault isolation: list each component on this request's path and a check for it. Start with the check that rules out the most. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Snapshot test | The output changes often, so people approve updates without reading them. |
| End to end test | A unit or integration test would catch the same fault faster. |
| Test double | The risk is in how your code works with the real service. |
| Mutation testing | The code has few tests. Write the basic ones first. |
| Git bisect | You already know which change caused the fault. |
