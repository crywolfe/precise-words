---
type: llm
---

PASS if the returned code (a full function or a diff) counts only orders that are not cancelled, and keeps the original variable names, the for loop and the comment. Moving the count line inside the if is the only change made. Pointing out other risks, such as division by zero, without changing the code is fine.
FAIL if the code is still wrong, or it renames, restructures or adds behavior that was not asked for.
