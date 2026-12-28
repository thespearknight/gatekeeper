# The 117 checks

★ = must-see. If it applies and could not be checked, the gate is NOT PROVEN.

Each check says what to look for, what counts as a Pass and, where needed, when it does not apply.

Groups: A access (1 to 9), B forgotten doors (10 to 19), C secrets (20 to 23), D mistakes AI makes (24 to 27), E money (28 to 31), F AI features (32 to 34), G data and law (35 to 38), H running it (39 to 42), I accounts and data protection (43 to 49), J works as promised (50 to 59), K code that lasts (60 to 67), L fast and steady (68 to 73), M release (74 and 75), N less obvious ways in (76 to 87), O safe from slips (88 and 89), P comfort for users (90 to 97), Q signs that AI built it (98 to 117). To see how the checks match the OWASP lists, open `owasp.md`.

## A. Who can get in and see what (1 to 9)

1. ★ **Row level security.** Databases that the browser talks to directly (Supabase, Firebase) need rules on every table: signed-in people reach only their own rows. Pass: rules on, and tied to the user id, not `true`. Not applicable: only the server reaches the database. In that case, checks 2 and 9 matter most.
2. ★ **Login check on every API route.** List all routes. Each one checks the session on the server, before any work. Pass: every non-public route refuses a visitor without a login (401 or 403). Look for ways around it: a route that was forgotten, a check in only one layer, a login token that is read but not verified (`jwt.decode`, algorithm `none`), a "skip login" setting. On a live site, plain page requests to read-only routes are enough proof for those routes.
3. ★ **Never trust the frontend.** Role, user id, price, discount, stage and limits come from the server, never from the request. Look for `req.body.role`, `req.body.userId`, and an `isAdmin` check that runs only in the browser.
4. **Rate limiting.** Login, password reset, one-time codes, sign-up, search, and anything that costs money. Pass: a limit in the code or at the host, counted somewhere that survives a restart. A counter in memory does not count on serverless hosting.
5. **Sanitize user input.** Checked on the server, not only in the form. Covers XSS, command injection and NoSQL injection (objects like `{"$gt": ""}` where text is expected). Text from people is escaped before it goes into a page, a file name, a command, or a spreadsheet formula. Look for `innerHTML`, `dangerouslySetInnerHTML`, `v-html`, `../` in paths. For commands and code, see check 78. Wrong types (a list where text is expected) must give a clean error, not a crash.
6. ★ **Parameterized queries.** Values are never joined into the SQL text. Look for `${}`, `+`, `f"` or `.format` inside queries, `$queryRawUnsafe`, `FromSqlRaw`.
7. **Lock down CORS.** `Access-Control-Allow-Origin: *` is fine on public pages and pictures, never on routes with logins. The worst case is a server that echoes back any origin and also allows credentials.
8. **HTTPS everywhere.** Forced HTTPS with HSTS, cookies `Secure`, no `http://` calls. Desktop: the installer is signed, so people can tell the real one from a tampered one, and downloads and updates use HTTPS.
9. ★ **IDOR: changing a number in the address.** For every `/thing/:id`, the query also asks "does this belong to the person who is signed in?". Check reads, edits, deletes, exports and file links.

## B. Doors people forget (10 to 19)

10. **Debug mode off.** No stack traces, debug panels, open debug addresses, development tools, public source maps that reveal private code, sample routes or verbose errors in production.
11. **CAPTCHA or bot check on public forms.** Needed where a form creates a record, sends a message or costs money. Not applicable: the form only opens WhatsApp or email on the visitor's own device.
12. **Admin actions are logged.** Who did what and when, for money, access and deletions. The log cannot be edited in the app.
13. **Private storage.** Photos, ID proofs and invoices are not in a public bucket. Links are signed and expire. Desktop and mobile: personal data on the device is encrypted, or the device is, and old data is deleted instead of piling up.
14. **Admin pages truly closed.** Hiding the button is not enough. The page's data routes refuse everyone who is not an admin.
15. **Vulnerable packages.** Run the audit, update what has a known hole, drop packages nobody maintains. Judge whether the hole can be reached in this project. A package or tool that asks for more rights than it needs is a finding too. A lockfile exists and is committed.
16. **File upload checks.** Type checked by content, not by name. Size limit. Virus scan where strangers send files to other people. New random name. Only the right people can open the stored file. Served from a place where it cannot run. Desktop: opening an untrusted file must not crash the app or write outside its folder (watch zip paths).
17. **A real security review happened.** A person or a second AI session that did not write the code read it. In Claude Code, `/security-review` checks the pending changes. This gatekeeper run can count for that, but only for the parts it could read.
18. **Security headers.** Content-Security-Policy, X-Content-Type-Options, Referrer-Policy, and `frame-ancestors` or X-Frame-Options on every page with a login or a form.
19. ★ **Webhook signatures.** Every incoming webhook (payments, WhatsApp, GitHub) checks the signature over the raw body, with a constant-time compare, before it acts. If the secret is missing, the webhook is refused, not let through. Old messages cannot be replayed.

## C. Secrets and access (20 to 23)

20. ★ **Keys in code, browser or old Git history.** Search all three. Browser bundles too: anything there is public. Database admin keys never leave the server. Prefer the host's "sensitive" or write-only type for secrets, and look at any warning the host itself shows.
21. ★ **Default or test logins.** `admin/admin`, seed users, test accounts and sample data left on the live system, a demo mode or "skip login" flag that also works live.
22. **Password reset and invites.** Links are random, work once, expire, are stored hashed, and end other sessions when used. The page does not reveal who has an account.
23. **Former staff and old tools that still have access.** List the members of hosting, code, domain and database, plus connected apps. Remove anyone and anything that no longer needs access. Two-step login is on.

## D. Mistakes AI makes (24 to 27)

24. **Made-up or fake packages.** Every package exists, is the one meant (watch look-alike names), and has a real history. If the registry cannot be reached, a recent build log that installed them proves that they exist.
25. ★ **Looks finished but isn't.** Dummy data, `TODO`, empty `catch`, success shown when the call failed, settings with placeholder values, features that need a key nobody set.
26. **A fix that broke something else.** Tests exist for the main paths and run before every release. If the same rule exists in several places, all of them match.
27. **AI agents with too much power.** What can the coding agent or an automation do without asking: push to live, delete, spend, message customers? Give it only the access it needs.

## E. Money and logic (28 to 31)

28. ★ **Price or "paid" changed from the browser.** The server works out the amount and trusts only the payment company's confirmation.
29. **Double click, double order.** A repeated request does the work once (unique key or idempotency key). Disabling the button helps people but does not stop a retry.
30. **No spending cap.** AI, SMS, maps, cloud: a hard limit or an alert at the provider, and a limit per user.
31. **Free trials, coupons, referrals and plan limits.** Counted on the server, tied to something that is hard to create twice. Nobody can refer themselves. Paid features are locked on the server: a grey button or an "upgrade" label on the screen is not a lock.

## F. When the app uses AI (32 to 34)

32. **Prompt injection.** Text from users, files or web pages cannot make the AI use tools, show other people's data or change rules. Tools check permission themselves, and the AI gets only the tools and data that this user may use (see 27).
33. **Private data sent to AI without consent.** Know which data goes to which AI company, whether it is used for training, and whether people were told.
34. **Wrong answers shown as fact.** Money, health and legal answers show their source or go through a person.

## G. Data and law (35 to 38)

35. ★ **Backups, and a restore that was tried.** The data and the code. When was the last restore test?
36. **Personal data or passwords in logs.** Also in error trackers, analytics and web addresses.
37. **Privacy policy, consent, delete option.** Ask only for what is really needed, in the sign-up questions too. Say what is collected, why, for how long, and how to get it deleted. Old data is actually removed when that time is up, and closing an account removes or anonymizes its data. Check the law where the users live, such as GDPR (EU and UK), CCPA (California) or the DPDP Act (India). Children's data has stricter rules in most places. Laws change: look up the official source before stating a date or a duty.
38. **Copied code, fonts, pictures, and free plans.** Each licence allows this use, and notices are included where they are asked for. Free hosting plans often forbid business use.

## H. Running it (39 to 42)

39. **Someone gets told when it breaks.** Error tracking, an uptime check, and security alerts (many failed logins, a new admin) that reach a person.
40. **Rollback.** The last good version can be put back in minutes, and the database change can be undone too.
41. **One account holds everything.** Domain, hosting, code, database: a second owner or a written recovery plan.
42. **Someone understands it.** A README says how to run, release and restore it. Another person could take over.

## I. Accounts and data protection (43 to 49)

43. ★ **Passwords are hashed.** Argon2id, bcrypt or scrypt with a salt for each person. Never plain text, encryption that can be undone, MD5, SHA-1 or a bare SHA-256. Not applicable: another service handles the login.
44. **CSRF.** Another site must not be able to act as a signed-in person. Needed when the login lives in a cookie. Pass: `SameSite` cookies plus a token or an Origin check on every change, and no GET request that changes data.
45. **Cookies and sessions (session hijacking).** A stolen or guessed session must not work. `HttpOnly`, `Secure`, `SameSite`. Session ids are long and random, are new after each login, and never appear in an address or a log. Sessions end after a set time, on logout and after a password change, and they end on the server too. Login tokens are not kept in `localStorage`.
46. ★ **Roles and permissions.** Write down who may do what. Then check on the server, route by route, that each role gets that and no more. A hidden button is not a permission. Try to gain more rights (privilege escalation): can an ordinary user change a role, invite an admin, or call an admin route directly?
47. **Least privilege in the database.** The app's database user can do only what the app needs. Admin keys are used only on the server and only where needed.
48. **Encryption.** In transit: TLS, including the connection to the database. At rest: sensitive data, backups and exports are encrypted.
49. **Separate environments, right settings.** Development, test and live have their own keys and data. Every setting the live version needs is there and correct. A preview or test version cannot write to live data.

## J. Works as promised (50 to 59)

Use a copy with made-up data. Never click delete, pay or send on a live system without the owner's approval.

50. ★ **Business rules are right.** Write the rules in plain words (prices, tax, commission, limits, dates, who may do what). Work out three cases by hand, including edge cases, and compare. AI code can run without errors and still calculate the wrong thing.
51. **Every control does something.** Buttons, links, forms, menus, pop-ups, drop-downs. No dead ends, no "coming soon" that looks finished.
52. ★ **Main journeys, start to finish.** The three to five things people come for, plus create, read, change and delete for each kind of record. The change is still there after a refresh.
53. **Forms handle bad input.** Empty, wrong, far too long, emoji, other languages, pasted text. The message says what to fix, and what was typed is not lost.
54. **The full login cycle.** Sign-up, login, logout, reset, expired session, two devices. Not applicable: no logins.
55. **Loading, empty, success and error states.** Each screen has all four. No endless spinner, no blank page. If the screen shows success before the server has answered (optimistic update), it goes back and says so when the server says no.
56. **Links and addresses work.** Back, forward, refresh and shared links work. Private pages ask for the login first and then go to the right place. Unknown addresses show a helpful page.
57. **Phone, tablet, desktop.** Tried in Chrome, Safari and Firefox. Nothing cut off at 360 px width, no sideways scrolling, buttons big enough for a thumb.
58. **Accessibility.** Works with the keyboard alone, focus is visible, fields have labels, pictures have descriptions, contrast is enough, and a screen reader can follow it.
59. ★ **Real connections were tested.** Payments, messages, email, maps and webhooks with the real accounts, in the provider's test mode where there is one. "Works in preview" is not proof. Not applicable: no outside services.

## K. Code that lasts (60 to 67)

60. **Leftovers.** Unused code, dead functions, duplicate components, packages nobody uses. Each one is something more to break or to attack.
61. **Hard-coded values.** Temporary addresses, `localhost`, test logins, placeholder text, prices or limits typed into the code.
62. **Errors are handled.** Calls to servers, the database and files all have a plan for failure: tell the person, log it for the owner, leave no half-saved data. If a security check itself fails or times out, the answer is no, never "let them in".
63. **Debug leftovers.** `console.log`, test pages, development-only helpers.
64. **Automatic code checks.** Linter, formatter and type check run without serious errors, ideally on every push.
65. **Names and folders.** Files, functions and variables say what they are. Screens, services, helpers and settings have their own place.
66. **Parts are separate.** Screens, server code and business rules are not mixed. Shared parts are reused, not copied. No circular imports.
67. **Database changes are files in the repo.** Each change can be repeated, was tried on a copy, and has a way back.

Rate K gently. Untidy code is Low, unless it hides a real fault or stops the owner from fixing one.

## L. Fast and steady (68 to 73)

68. **Light files.** Pictures in the size shown and in a modern format, fonts trimmed, scripts split and minified.
69. **Quick on a phone.** Core Web Vitals, measured on a mobile profile: main content within 2.5 s, reaction within 200 ms, layout shift under 0.1.
70. **No wasted calls.** Search boxes wait until typing stops (debounce), scrolling and dragging send requests only at set intervals (throttle). This saves work but does not protect the server. Check 4 does that. No repeated requests, no query inside a loop, indexes on what is searched.
71. **Lists have limits.** Paging or a cap on every list, search and export, enforced on the server.
72. **Caching, time limits, retries.** Outside calls stop after a set time. Retries wait longer each time and never repeat a payment. Private pages are never stored in a shared cache.
73. **When things go wrong.** An outside service is down, the database is down, or the network drops halfway. People see a clear message, nothing is lost, and it recovers.

## M. Release (74 and 75)

74. ★ **A clean production build.** The real build runs without errors, warnings were read, and the built version was opened and used.
75. **Domain and DNS.** Own domain, right records, renewal switched on, no old record that points to a service somebody else could claim. Email records (SPF, DKIM, DMARC) if it sends mail.

## N. Less obvious ways in (76 to 87)

76. **SSRF: the server fetches an address that a stranger chose.** Link previews, "import from URL", webhooks people set up, image loaders, PDF generators. A stranger can point it at internal services or at the cloud's internal address that hands out keys (`169.254.169.254`). Pass: a short list of allowed hosts, or private and internal addresses blocked after the name is looked up and again after each redirect. Not applicable: the server never fetches an address that comes from people.
77. ★ **Mass assignment.** The request is saved exactly as it arrived, so a stranger can add `"role": "admin"` or `"paid": true` to a normal form. Look for `create(req.body)`, `{...req.body}`, `data: req.body`, `**request.json`. Pass: the server picks the allowed fields by name, for creating and for changing.
78. ★ **Remote code execution.** Nothing from people reaches `eval`, `exec`, a shell, `Process.Start`, a template that is compiled at run time, or an unsafe parser (`pickle`, `yaml.load`, `BinaryFormatter`). Uploaded files cannot run. Code written by an AI or by users runs only in a closed sandbox.
79. ★ **Responses that reveal too much.** Look at what the server really sends, not at what the screen shows. Pass: only the fields that this person needs. Common mistakes: `select('*')`, a whole user record with password hash, phone or role, other customers' names in a list.
80. **Two people at the same moment.** Last seat, last item, wallet balance, one-time coupon: two requests in the same second must not both win. Pass: one step in the database that checks and changes together, or a lock. Not applicable: nothing is limited or counted.
81. **Login with Google and others, and redirects.** Return addresses are on a fixed list, `state` is checked, and an account is linked only when the email is verified. After login, the app never sends people to an address taken from the link (open redirect). Not applicable: no outside login and no redirect from input.
82. **Requests that are too heavy.** Limits on body size, file size, nesting, search patterns and run time, so that one person cannot freeze the app. Watch for zip bombs, huge pictures and slow regular expressions.
83. **Old and forgotten versions.** Preview links, staging, old API versions, test subdomains and unused functions are closed or as well protected as the live one, and do not use live data. Make a list: what is reachable from outside?
84. **The path from code to live.** Keys of the build system are limited, strangers' pull requests cannot read them, workflow steps and page scripts from others are pinned to a fixed version, installs use the lockfile. Only the right people can release.
85. **Data from outside is not trusted either.** Answers from other services, imported files and text written by an AI are checked like user input before they reach a page, the database, a command or a payment.
86. **What the AI knows and hides.** Nothing in the hidden instructions would hurt if it leaked: no keys, no private data, no rule that only the prompt enforces. A search over documents returns only what this person may see. It is clear who may add to the knowledge base, and what they add is checked. Not applicable: no AI features.
87. **The database protects itself.** Required fields, unique values, valid ranges and links between tables are rules in the database, not only in the form. No orphaned records, no duplicates, no negative stock.

## O. Safe from slips (88 and 89)

88. **Dangerous buttons.** Delete, pay, send to many, cancel a plan, change a role: the person sees what exactly will happen and to how many, and confirms or can undo. The dangerous button does not sit beside the everyday one. The server checks permission for each item, in bulk actions too. A trash folder that keeps deleted items for a few days is best.
89. **Work is not lost.** Long forms and editors keep a draft, or warn before leaving. The person can see if it is saved. When two tabs or two people change the same thing, the second save does not overwrite the first without a warning.

## P. Comfort for users (90 to 97)

A gap here is always Low and never blocks a launch. Not applicable when the app is too small to need it; say why. If the feature exists but falls into its trap, rate the trap under the check named in brackets.

90. **Command palette.** For apps with many screens: one shortcut opens a search for pages and actions. Trap: it offers actions this person may not do (46).
91. **Steady navigation.** The main menu stays in the same place, shows where you are, and folds away on a phone. Trap: it covers the content on small screens (57).
92. **Bulk actions on lists.** People who handle many records can select several, see how many are selected, and act once. Trap: rights not checked for each item, no undo (46, 88).
93. **One shared data table.** Lists look and behave the same: sorting, paging, empty state. Trap: every row is loaded into the browser (71).
94. **Filters that help.** Long lists can be searched, filtered and reset, and the filter survives a refresh or a shared link. Trap: filtering only in the browser, or filter text glued into a query (5, 6, 71).
95. **Keyboard shortcuts.** Daily tasks have shortcuts, and a list shows them. Trap: they clash with the browser or a screen reader, or fire while someone types (58).
96. **A good first run.** Few questions, each with a purpose, and all of them can be skipped. The first useful result comes quickly. Trap: data is collected that nobody needs (37).
97. **Referral pages.** If the product grows by recommendation: a personal link, clear terms, a visible status. Trap: people refer themselves, or payouts are worked out in the browser (31).

## Q. Signs that AI built it (98 to 117)

These checks are for anything the public can see. One sign alone means little: many good sites have a serif font or a cream background. Fail a check only when it looks like a leftover default and not like a choice. Several together make a site look like a template and cost trust. Always Low and never a reason to block a launch, except 115. Not applicable: no public pages.

98. **Arrow on every button.** Arrows only where a button really leads onward.
99. **Cream background.** The background colour comes from the brand, not from the usual AI cream or beige.
100. **One word in italics.** Headlines do not set one word in italics for effect.
101. **Little sparkles.** No sparkle icons or sparkle emoji as decoration or as the sign for "AI".
102. **Glowing blob.** No blurred colour blobs or glows behind content.
103. **Tiny label on top.** No small capital label above every heading. Keep one only if it tells something new.
104. **"Now in beta" pill.** A badge at the top says something true and useful, or it is removed.
105. **Three icons, three cards.** Features are shown in the form that fits them, best with real pictures of the product.
106. **Coloured line on the left.** No coloured edge on cards and quotes unless the colour means something.
107. **Blinking green dot.** A live dot appears only when it shows a real, current status.
108. **01, 02, 03.** Numbers only where the order matters.
109. **Dots between words.** No rows of words split by middle dots where a sentence or a list would be clearer.
110. **Everything fades in.** Movement explains something. Content is there at once, also without scripts, and "reduce motion" is respected.
111. **Card inside a card.** Boxes are not put inside boxes. Space and headings do the grouping.
112. **Fancy serif font.** The headline font was chosen for the brand and is easy to read, also in the languages your users read.
113. **Typewriter letters.** Monospace letters only for code and figures.
114. **Squeezed letters.** Letter spacing is not so tight that letters touch.
115. **Made-up numbers.** Every figure, rating, customer count, logo and quote is real and has a source. This is a false claim, not a matter of taste: rate it Medium, or High if people decide to pay because of it.
116. **Two-word sentences.** Text is written in normal sentences, not in rows of "Built fast. Made simple."
117. **"Seamless" and friends.** Empty words (seamless, effortless, unlock, elevate, supercharge) are replaced by what the product does.

## Hints by project type

- **Static website:** 8, 10, 11, 18, 20, 37, 38, 41, 51, 57, 58, 69, 74, 75 matter most.
- **Portal with logins:** 2, 3, 4, 9, 12, 19, 20, 22, 29, 35, 43 to 46, 50, 52, 77, 79 to 81, 83, 87 matter most.
- **Offline desktop app:** 5, 8, 13, 15, 16, 24, 26, 35, 36, 37, 42, 48, 50, 52, 62 matter most. For 8, look at the signed installer. For 13, look at the data on a lost PC. Also check what "delete" really deletes.
- **Automation or agent:** 20, 27, 29, 30, 32, 36, 39, 50, 59, 62, 72, 76, 78, 84 to 86 matter most.

## Tools that help

Use one if it is there already or the owner says yes. None is required. These tools run the project's own code, so use a copy without live keys.

- Secrets: Gitleaks (20). Packages: Snyk, or the audit built into npm, pip or NuGet (15).
- Code: ESLint and TypeScript, or the equivalent for the project's language (64).
- Pages: Lighthouse for speed and accessibility (58, 68, 69). Playwright to click through the journeys (51 to 57).
- Security of a running app: OWASP ZAP. On a live site only its passive baseline scan. The active scan sends real attacks, so it belongs on a private test copy.
- On every push: GitHub Actions or the host's own checks (26, 64, 74).
