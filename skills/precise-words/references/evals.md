# Evals

## Test set

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Golden dataset | Examples with answers that experts have verified. | Check if the AI is any good | Build a golden dataset of 50 real requests. Mark which answers I need to have an expert verify. |
| Held out set | Examples kept away from development and used only for the final score. | Make sure it really works | Split the examples 70/30. Tune prompts on the first part only and report the score on the held out set. |
| Stratified sample | A sample with a set number from each category. | Use a good mix | Draw a stratified sample: 25 documents each from short, long, scanned and handwritten. |
| Balanced problem set | Cases where a behavior should occur and cases where it should not. | It searches too often | Build a balanced problem set: 30 questions that need a web search and 30 that don't. |
| Reference solution | A known correct output that passes every grader. | Is this test fair? | Write a reference solution for each task and confirm it passes every grader before you test a model. |

## Graders

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Code based grader | A deterministic check written in code. | Check the output automatically | Write code based graders for everything with an exact answer: valid JSON, correct total, required fields present. |
| LLM as judge | A model that scores output against written criteria. | Have AI grade it | Use an LLM as judge: one criterion per call, pass or fail, with a quoted reason. Allow "unknown." |
| Pairwise comparison | A grader picks the better of two outputs. | Which version is better? | Run a pairwise comparison of prompts A and B on 100 inputs. Randomize which output appears first. |
| Judge calibration | Comparing a model judge's grades with human grades, then adjusting the judge. | Can I trust the judge? | Calibrate the judge against 100 human graded examples. Show agreement, false passes and false fails. |
| Inter rater agreement | How often independent graders give the same score. | Do our reviewers agree? | Measure inter rater agreement on 50 outputs graded by two reviewers. Report Cohen's kappa and list the disagreements. |

## Agents

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Outcome grading | Scoring the end result, such as whether the file was saved. | Did it finish the job? | Use outcome grading: check that the booking exists in the database. Ignore what the agent claimed. |
| Trajectory evaluation | Scoring the steps and tool calls the agent took. | Look at how it got there | Run a trajectory evaluation: flag repeated calls, unneeded tools and any skipped approval. |
| pass@k | The chance that at least one of k attempts succeeds. | Can it ever do this? | Run 10 trials per task and estimate pass@1 and pass@5. |
| pass^k | The chance that all k attempts succeed. | Is it consistent? | Run 10 trials per task and estimate pass^3. List the tasks that fail intermittently. |
| Isolated trial | Each attempt starts from a clean environment. | The results keep changing | Run isolated trials: reset the files, database and cache before each attempt. |

## Measures

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Precision and recall | Precision: the share of flagged items that are correct. Recall: the share of real items found. | How accurate is it? | Report precision and recall for the PII detector separately, broken out by entity type. |
| Groundedness | Whether the supplied sources support each claim. | Is it making things up? | Score groundedness: split the answer into claims and mark each one supported, contradicted or absent from the source. |
| Partial credit | Points for the steps completed in a multistep task. | It got most of it right | Score with partial credit: one point for each of the five steps, along with the full pass rate. |
| Error analysis | Reading failures and grouping them by cause. | Why does it fail? | Do an error analysis of 50 failures. Group them by cause, count each group and show one example. |
| Cost per successful task | Total spend divided by the number of tasks completed correctly. | Is it worth the price? | Compare these models on cost per successful task, pass rate and median latency. |

## Trusting the score

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Regression suite | Tasks the system already passes, rerun after every change. | Make sure nothing broke | Move the tasks we reliably pass into a regression suite. Run it on every prompt or model change. |
| Ablation | Removing one component to measure what it contributes. | Does this part help? | Run an ablation: remove the examples, then the retrieval step, one at a time. Report the change in pass rate. |
| Contamination | Test material was in the training data or the prompt, which can inflate the score. | This score looks too good | Check for contamination: search our prompts for test items and compare scores on newly written tasks. |
| Saturation | The system passes nearly every task, so the score can't show improvement. | Every model scores the same | Check for saturation: list the tasks every model passes and write 20 harder ones. |
| Adversarial test set | Inputs written to make the system fail. | Try to break it | Write an adversarial test set of 20 inputs: contradictory instructions, missing data, requests outside its scope. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| LLM as judge | Code can check the answer exactly. |
| pass@k | Users get one attempt. Report pass^k or the single attempt pass rate. |
| Pairwise comparison | You need to know whether either output is good enough to ship. |
| Trajectory evaluation | Many paths are valid and only the result matters. |
| Adversarial test set | The system still fails ordinary requests. Fix those first. |
