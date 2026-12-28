---
description: "Names minimal diff and changes one line"
tags: [task]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Use precise-words on this request, then do it. the average comes out too low, fix it. last time it rewrote the whole thing and i had to redo my review

```python
def avg_order(orders):
    # skips cancelled orders
    tot = 0
    n = 0
    for o in orders:
        if o["status"] != "cancelled":
            tot = tot + o["amount"]
        n = n + 1
    return tot / n
```
