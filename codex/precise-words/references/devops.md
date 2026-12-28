# DevOps and observability

## Shipping

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Continuous integration | Every change is merged often, then built and tested automatically. | Automate the checks | Set up continuous integration on every pull request: lint, tests, build. Keep it under 10 minutes. |
| Canary release | Sending a new version to a small share of traffic first. | Release it carefully | Plan a canary release: 5% for 30 minutes, then 50%, then all. Roll back if errors exceed 1%. |
| Blue green deployment | Two identical environments, with traffic switched from one to the other. | Deploy without downtime | Set up a blue green deployment. Explain how database changes stay compatible with both versions. |
| Rollback plan | The steps, trigger and owner for returning to the previous version. | Undo it if it breaks | Write a rollback plan: the metric that triggers it, the commands, who decides, and what can't be reversed. |
| Immutable artifact | One build, promoted unchanged through every environment. | It worked in staging | Build one immutable artifact and promote the same container digest from staging to production. |

## Infrastructure

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Infrastructure as code | Servers and settings defined in versioned files. | Set up the servers | Write infrastructure as code in Terraform for this service. Show me the plan output before applying it. |
| Configuration drift | Live settings no longer match the declared ones. | Someone changed something | Check for configuration drift: compare production with the Terraform files and list each difference. |
| Autoscaling | Adding and removing instances automatically based on load. | Handle the busy hours | Configure autoscaling from 2 to 10 workers based on queue depth, with a five minute cooldown. |
| Readiness probe | A check that tells the platform whether an instance can accept traffic. | Requests fail during deploys | Add a readiness probe that passes only after startup finishes. Keep the liveness probe separate. |
| Resource limits | The maximum CPU and memory a container may use. | One container uses everything | Set resource limits from the 95th percentile of the past 14 days of usage, plus 20%. |

## Telemetry

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Structured logging | Logs written as named fields that can be searched. | Add some logging | Add structured logging in JSON: time, level, route, status, duration. Mask personal data. |
| Distributed tracing | Recording one request's path and timing across services. | Find the slow part | Add distributed tracing with OpenTelemetry to checkout, with a span for each external call. |
| Correlation ID | One identifier attached to every log and call for a request. | Follow one request | Create a correlation ID at the gateway, pass it to every service and include it in every log line. |
| RED metrics | Rate, errors and duration for each service. | What should we monitor? | Build a dashboard of RED metrics for each service, with duration at the 50th, 95th and 99th percentiles. |
| Metric cardinality | The number of distinct label combinations in a metric. | The monitoring bill is too high | Find the metrics with the highest cardinality. Remove labels such as user ID and full URL. |

## Targets and alerts

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Service level objective | A reliability target over a set period. | Make it reliable | Define a service level objective: 99.9% of checkout requests succeed in under 500 ms over 28 days. |
| Error budget | The amount of failure the objective allows. | Can we ship this week? | Calculate our remaining error budget for this period and write the rule for what we stop doing when it runs out. |
| Burn rate alert | An alert based on how fast the error budget is being used. | Tell me when it breaks | Add burn rate alerts: page at a burn rate of 14.4 over one hour, open a ticket at a burn rate of 1 over three days. |
| Symptom based alert | An alert on what users experience instead of internal causes. | We get too many alerts | Replace the CPU and memory pages with symptom based alerts: failed checkouts and slow page loads. |
| Synthetic monitoring | Scripted requests that test the service from outside. | Find out before customers do | Set up synthetic monitoring: sign in and load one report every five minutes from three regions. |

## Incidents and recovery

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Runbook | Written steps for handling a known problem. | What do I do at 2 AM? | Write a runbook for a full disk: how to confirm it, commands to run, expected output, when to escalate. |
| Severity level | A defined scale of impact that sets the response. | How bad is it? | Define four severity levels by customer impact, with response time and who gets paged for each. |
| Blameless postmortem | A review of causes and fixes that assigns no personal fault. | Write up what happened | Draft a blameless postmortem from these notes: impact, timeline, contributing causes, actions with owners and dates. |
| Recovery point objective | The most data, measured in time, you can afford to lose. | Set up backups | Design backups for a recovery point objective of 15 minutes and a recovery time objective of one hour. |
| Chaos experiment | Causing a controlled failure to test how the system recovers. | Will it survive an outage? | Design a chaos experiment for staging: stop one database node, state what should happen and set the condition for stopping. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Canary release | You have so little traffic that 5% of it would tell you nothing. |
| Autoscaling | The limit is the database. More instances would add load to it. |
| Service level objective | No one will act when the target is missed. |
| Chaos experiment | You have no monitoring or tested rollback yet. |
| Distributed tracing | The system is a single service. Start with structured logs and profiling. |
