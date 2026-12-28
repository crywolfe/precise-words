# Data analysis

## Framing the question

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Unit of analysis | What one row or observation represents. | Analyze this spreadsheet | State the unit of analysis first: is each row a customer, an order or a visit? |
| Operational definition | The exact, measurable rule for a concept. | How many active users? | Count active users with this operational definition: one or more logins in the past 28 days. |
| Baseline | The reference value a result is compared with. | Is this good? | Compare this month with a baseline: the average of the same month in the past three years. |
| Exploratory data analysis | A first pass over distributions, gaps and relationships. | Find something interesting | Run an exploratory data analysis: distributions, missing values, correlations. List five questions worth testing. |
| Falsifiable hypothesis | A claim that data could prove wrong. | See if the campaign worked | Write a falsifiable hypothesis for this campaign and name the result that would reject it. |

## Cleaning

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Missingness pattern | Where values are absent, and whether that relates to other variables. | Deal with the blanks | Describe the missingness pattern by column and by region before you fill or drop anything. |
| Imputation | Filling missing values by a stated rule. | Fill in the gaps | Impute missing ages with the regional median. Add a column that flags each imputed value. |
| Outlier detection | Finding values far from the rest by a stated rule. | Remove the weird numbers | Detect outliers with the 1.5 IQR rule. List each with a likely cause. Delete none. |
| Deduplication key | The fields that decide whether two records are the same. | Remove duplicates | Use email plus order date as the deduplication key. Keep the latest record and report how many you removed. |
| Tidy data | One row per observation, one column per variable. | Fix the layout | Reshape this into tidy data: one row per store per month. |

## Comparing

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Segmentation | Splitting results by group. | Break it down | Segment revenue by plan and region. Show which segments account for the decline. |
| Cohort analysis | Tracking groups that started in the same period. | Are customers staying? | Run a cohort analysis by signup month: percent still active at 30, 60 and 90 days. Open with one sentence on whether customers are staying. |
| Normalization | Dividing by size so that groups can be compared. | Compare the offices | Normalize by headcount: show tickets per employee beside the raw totals. |
| Year over year | Comparing a period with the same period a year earlier. | Are we growing? | Show year over year growth for each month so seasonal swings don't distort the comparison. |
| Percentile | The value below which a given share of the data falls. | What's typical? | Report the 50th, 90th and 99th percentiles of response time beside the mean. |

## Inference

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Confidence interval | A range showing the sampling uncertainty around an estimate. | How sure are you? | Give the 95% confidence interval for each conversion rate beside the point estimate. |
| Effect size | How large a difference is, separate from its statistical significance. | Does it matter? | Report the effect size in dollars per customer beside the p value. |
| Confounder | A variable that affects both the supposed cause and the outcome. | What caused this? | List likely confounders between training and sales, then control for tenure and region. |
| Statistical power | The chance a test detects a real effect of a given size. | Is this enough data? | Calculate the sample size per group for 80% power to detect a rise from 10% to 12% at a 5% significance level. |
| Selection bias | The sample differs systematically from the population. | Can we trust this survey? | Assess selection bias: who was unable or unlikely to respond, and which way would that push the result? |

## Checking and reporting

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Sensitivity analysis | Rerunning the result under different assumptions. | Double check it | Run a sensitivity analysis: vary churn from 3% to 8% and show how the forecast changes. |
| Simpson's paradox | A trend within groups that disappears or reverses when they are combined. | The totals look off | Check for Simpson's paradox: does the overall trend hold within each department? |
| Reproducible analysis | Work another person can rerun and get the same numbers. | Show your work | Make this a reproducible analysis: include the code, the filters and the row count after each step. |
| Data dictionary | A table describing every column. | Explain the columns | Write a data dictionary: column, type, meaning, allowed values, percent missing. |
| Leading indicator | A measure that changes before the outcome does. | What should we track? | Propose three leading indicators of renewal and test each against last year's data. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Imputation | The missing values are themselves meaningful, such as a skipped question. |
| Outlier detection | The extreme values are the subject, as in fraud. |
| Cohort analysis | Each group has too few people to give stable percentages. |
| Normalization | The total itself drives the decision, such as a budget. |
| Year over year | Last year was unusual, or the business changed since then. |
