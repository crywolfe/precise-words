# Evals for precise-words

12 cases: five trigger, three task, two edge, two security.

Run the task, edge and security cases with and without the skill, from the folder that holds `.claude-plugin`:

    claude plugin eval . --tag task edge security --runs 3 --model claude-sonnet-5-6 --judge-model claude-sonnet-5-6 --no-publish --max-cost-usd 10

Run the trigger cases with the skill only, so that the trigger check counts toward the score:

    claude plugin eval . --tag trigger --ablation none --runs 3 --model claude-sonnet-5-6 --no-publish --max-cost-usd 5

Every run and every judge is a real model call on your account. Without `--no-publish`, the report may also be saved to claude.ai as a private page.

Change the skill or the evals, never both in the same change.
