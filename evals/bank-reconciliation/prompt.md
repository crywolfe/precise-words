---
description: "Names reconciliation and explains all three differences"
tags: [task]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Use precise-words on this request, then do it: the bank says 18,420 and my books say 17,985. figure out what is going on.

Bank statement, November (opening balance 10,105)
11/03 deposit 6,200
11/12 check 1041 -850
11/20 deposit 3,000
11/28 service fee -35

My ledger, November (opening balance 10,105)
11/03 deposit 6,200
11/10 check 1041 -580
11/18 deposit 3,000
11/27 check 1042 -740
