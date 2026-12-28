# Application security

## Input and output

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Parameterized query | SQL sent separately from its values, so input can't change the command. | Prevent SQL injection | Replace every concatenated SQL string with a parameterized query. List the files you changed. |
| Output encoding | Converting special characters so the browser treats them as text. | Stop script injection | Apply output encoding to all user content, using the right method for HTML, attributes and JavaScript. |
| Allowlist validation | Accepting only values on an approved list. | Block bad input | Use allowlist validation for the sort field: name, date or status. Reject everything else. |
| Content security policy | A response header that limits where scripts and other content can load from. | Lock down the page | Write a content security policy that allows scripts only with a nonce. Start in report only mode. |
| Server side request forgery | An attacker makes your server send requests to addresses they choose. | Let users import from a URL | Review this import for server side request forgery. Allow only listed hosts and block private IP ranges, including after redirects. |

## Identity and sessions

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Phishing resistant MFA | A second factor tied to the real site, such as a passkey or security key. | Make login safer | Add phishing resistant MFA with passkeys. Describe the recovery process for a lost device. |
| Password hashing | Storing a slow, salted, one way hash instead of the password. | Store passwords safely | Use Argon2id for password hashing with a unique salt per user. Upgrade old hashes at the next login. |
| Session fixation | An attacker sets a victim's session ID before login, then uses it. | Fix the sessions | Prevent session fixation: issue a new session ID at login and at every change of privilege. |
| Cross site request forgery | Another site causes a signed in browser to submit a request. | Protect the forms | Add cross site request forgery tokens and SameSite cookies to every request that changes data. |
| Short lived token | A credential that expires soon, which limits its use if stolen. | Tokens never expire | Use short lived access tokens of 15 minutes with rotating refresh tokens. Revoke the session if one is reused. |

## Access control

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Role based access control | Permissions are assigned to roles, and roles to users. | Only admins should see this | Add role based access control. Show a table of roles by action and enforce it on the server. |
| Broken object level authorization | The app fails to check that a user may access a specific record. | Can users see each other's data? | Check every endpoint that takes an ID for broken object level authorization. Add a test where user A requests user B's record. |
| Deny by default | Access is refused unless a rule allows it. | Close the gaps | Make routing deny by default. List every public route and explain why it is public. |
| Tenant isolation | Keeping each customer's data separate in a shared system. | Keep client data separate | Enforce tenant isolation with row level security on tenant_id. Add a test that queries across tenants and expects zero rows. |
| Separation of duties | No one person can complete a sensitive action alone. | One person can do too much | Add separation of duties: refunds over $1,000 need approval from someone other than the requester. |

## Secrets and data

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Secret rotation | Replacing credentials on a schedule or after exposure. | Change the API key | Write secret rotation steps with no outage: issue the new key, deploy it, verify, revoke the old one. |
| Secrets manager | A service that stores credentials, controls access and logs their use. | Where do I put the key? | Move these keys from .env files into a secrets manager. Scan the git history for any that were committed. |
| Encryption at rest | Encrypting stored data. | Protect the files | Add encryption at rest for uploads. State who holds the keys and which threats this does not cover. |
| Data minimization | Collecting and keeping only what the purpose requires. | Reduce our exposure | Apply data minimization to this form: for each field, state its purpose and how long we keep it, or remove it. |
| Pseudonymization | Replacing identifiers with tokens that separate information can link back. | Make the data anonymous | Pseudonymize names and emails with keyed tokens and store the key separately. State the remaining risk of identification. |

## Finding and ranking weaknesses

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Attack surface | Every point where an attacker could try to get in or get data out. | What should we worry about? | Map the attack surface of our app: public endpoints, uploads, webhooks, admin pages, third party scripts. |
| Dependency scanning | Checking libraries against lists of known vulnerabilities. | Are our packages safe? | Set up dependency scanning. Rank the results by severity and by whether our code calls the affected function. |
| Static analysis | Examining code for faults without running it. | Check the code for problems | Add static analysis to every pull request. Block on high severity findings and explain each one. |
| Defense in depth | Several independent controls, so one failure doesn't expose the system. | One check isn't enough | Review this upload feature for defense in depth: list the control at each layer and what happens if it fails. |
| CVSS score | A standard severity rating from 0 to 10. | What do we fix first? | Give each finding a CVSS score, then rank by internet exposure and the sensitivity of the data involved. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Allowlist validation | The field is free text, such as a name or a comment. Use output encoding. |
| Password hashing | You must read the value back, such as an API key. Use a secrets manager. |
| Pseudonymization | The data must be anonymous. Pseudonymized data can still be linked to a person. |
| Separation of duties | The team is too small to staff it. Log and review the actions instead. |
| CVSS score | You need a business priority. The score ignores your data and your exposure unless you add them. |
