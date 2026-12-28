# Backend and API design

## API design

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Resource oriented design | URLs name things; HTTP methods act on them. | Make the API cleaner | Redesign these endpoints with resource oriented design. Show old and new routes side by side. |
| Problem details | A standard JSON format for errors, defined in RFC 9457. | Return better errors | Return errors as RFC 9457 problem details: type, title, status, detail and our request ID. |
| API versioning | Running old and new versions of an interface at the same time. | We need to change the API | Add API versioning in the URL path. Keep v1 running for six months and publish its shutoff date. |
| Webhook | An HTTP request the server sends to a subscriber when an event occurs. | Tell us when it changes | Add a webhook for order.shipped with a signed payload and retries for 24 hours. |
| Partial update | Changing only the fields that were sent. | Let them edit one field | Support partial updates with JSON Merge Patch: absent fields stay the same and null removes a field. |

## Load

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Rate limiting | A cap on requests per client over a period. | Stop people from overusing it | Add rate limiting at 100 requests per minute per API key. Return 429 with a Retry-After header. |
| Horizontal scaling | Adding more server instances instead of a larger server. | Make it handle more traffic | Prepare this service for horizontal scaling: list all state kept in memory or on local disk and move it to shared storage. |
| Cache invalidation | Removing or refreshing cached data when the source changes. | Users see old data | Add cache invalidation: clear the product entry on every price update, with a five minute expiry as backup. |
| Connection pooling | Reusing open database connections across requests. | We run out of connections | Add connection pooling. Calculate the pool size from the instance count and the database limit. |
| Load shedding | Rejecting low priority work when the system nears capacity. | It goes down at peak times | Add load shedding: at 80% capacity, reject report exports with 503 and keep checkout available. |

## Data storage

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Composite index | An index on two or more columns in a set order. | This query is slow | Propose a composite index for filtering on tenant_id and sorting by created_at. Show the query plan before and after. |
| Denormalization | Storing duplicate data so reads need fewer joins. | There are too many joins | Denormalize the customer name into the orders table. Explain how you will keep the copy current. |
| Optimistic locking | A write succeeds only if the record hasn't changed since it was read. | People overwrite each other's edits | Add optimistic locking with a version column and return 409 on a conflict. |
| Read replica | A copy of the database that serves reads. | Reports slow down the app | Send reporting queries to a read replica. List the screens that can tolerate slightly old data. |
| Soft delete | Marking a row as deleted while keeping it. | Let them undo a delete | Add soft delete with a deleted_at column. Exclude those rows by default and purge them after 30 days. |

## Messaging

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Message queue | Holds work until a worker is ready to process it. | Do it in the background | Move PDF generation to a message queue. Return 202 with a status URL. |
| Dead letter queue | Holds messages that failed repeatedly. | Some jobs disappear | Send a message to a dead letter queue after five failures and alert when that queue has any messages. |
| Publish and subscribe | A sender emits an event; every subscriber receives a copy. | Notify the other services | Use publish and subscribe for order.created so email and analytics each receive the event independently. |
| Transactional outbox | An event is saved in the same transaction as the data, then sent by a separate process. | Events go missing | Use a transactional outbox so an order and its event are saved together. Show the table and the sender process. |
| Backpressure | A slow consumer makes the producer slow down. | The queue keeps growing | Add backpressure: 10 unacknowledged messages per worker, and pause intake at 5,000 queued. |

## Failures across services

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Circuit breaker | Stops calls to a failing dependency for a set time. | One service takes down the rest | Add a circuit breaker to the tax service: open after five failures in 30 seconds, test again after 60. |
| Timeout budget | A total time limit divided among downstream calls. | Requests hang | Set a timeout budget of two seconds for this request and divide it among the three calls. |
| Bulkhead | Separate resource pools so one workload can't use up everything. | Exports block everything else | Add a bulkhead: give PDF export its own pool of four workers. |
| Eventual consistency | Copies of data may differ for a time, then match. | Can the data lag a little? | List which reads can accept eventual consistency, the longest delay allowed and which reads need the latest value. |
| Saga | A process across services in which each step has an action that reverses it. | Undo the order if anything fails | Design a saga for reserve, charge and ship. Give the compensating action for each step. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Horizontal scaling | One slow query or missing index is the cause of the load. |
| Denormalization | Writes are frequent and stale copies would cause errors. |
| Message queue | The user needs the result in the same response. |
| Saga | All the data is in one database. Use a single transaction. |
| Optimistic locking | Conflicts are constant, so most writes would be rejected. |
