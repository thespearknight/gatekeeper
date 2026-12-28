# Gatekeeper

**Gatekeeper checks an app before it goes live and tells you what could go wrong.** It reads the code, the Git history, the settings and the live site, goes through 117 checks, and shows proof for every result. You get one verdict, a ranked list of problems in plain words, and a fix for each one.

It is made for apps, websites, portals, tools and automations that were built with AI. AI writes code that looks finished and runs in the browser, while the login check, the backup or the spending limit is missing. Gatekeeper looks for exactly those gaps.

It is a skill for Claude and for other assistants that read `SKILL.md` files.

## What it does, step by step

1. **Finds the whole project:** code, live address, hosting settings, database, logs.
2. **Names the type:** website, portal, desktop app, automation and so on. Checks that do not apply are left out, with the reason.
3. **Scans it.** One script looks for keys in the code and in old Git commits, risky code, and packages that are fake or have known holes. A second script looks at the live site's HTTPS, security headers, cookies and private files left open.
4. **Judges all 117 checks by reading the code.** Each one gets Pass, Fail, Not applicable or Couldn't check, with the file and line, the setting, or the response that proves it. A scan hit alone never counts as a problem.
5. **Ranks the problems** by the harm they can do: Critical, High, Medium, Low.
6. **Gives a verdict:**
   - **FAIL**: something serious is open. Release blocked.
   - **NOT PROVEN**: nothing serious found, but an important part could not be checked.
   - **CONDITIONAL PASS**: only smaller items are left, and you accept them with a plan.
   - **PASS**: good to go.
7. **Proposes fixes and waits.** It changes nothing until you say yes, then fixes one thing at a time and checks it again.

## What it is useful for

- **Before launch:** find out if a vibe-coded app is safe to show to real users.
- **Before you hand over or sell:** give a client a clear list with proof.
- **After a big change:** see if a fix opened a new hole.
- **Before you take payments or personal data:** check prices, "paid" states, privacy, backups.
- **When you did not write the code:** understand what a freelancer or an AI delivered.
- **When you are not a security expert:** each problem says what could happen, where it is, and what to do.

## What a result looks like

A made-up example:

```
Booking portal: FAIL
Pass 66, Fail 6, Not applicable 35, Couldn't check 10

1. [Critical] Anyone can read other people's bookings
   What could happen: a customer changes the number in the address and sees
   names and phone numbers of all customers.
   Where: api/bookings.js, line 24
   Fix: also ask the database for the signed-in user's id (about 10 minutes)

2. [High] No backup of the database
   ...

Couldn't check: the payment webhook. Needs access to the payment settings.
Next: fix 1, switch on backups, run the check again
```

The scan script on a small demo app with planted holes:

![Scan output that lists possible problems with check number, file and line](assets/scan.png)

## What it checks

The 117 checks come in 17 groups:

| Group | Examples |
| --- | --- |
| Who can get in and see what | logins on every route, row level security, other people's records |
| Doors people forget | open admin pages, public file storage, webhooks, security headers |
| Secrets and access | keys in code, in the browser and in old Git history, test logins |
| Mistakes AI makes | packages that do not exist, code that only looks finished |
| Money and logic | prices changed from the browser, double payments, no spending cap |
| Apps that use AI | prompt injection, private data sent out |
| Data and law | backups, personal data in logs, privacy policy, licences |
| Running it | alerts, rollback, everything in one person's account |
| Accounts and data protection | password hashing, roles, CSRF, cookies, encryption |
| Works as promised | business rules, main journeys, forms, phones, accessibility |
| Code that lasts | leftovers, error handling, linting, database changes |
| Fast and steady | load speed, paging, timeouts, behaviour when things fail |
| Release | production build, domain and DNS |
| Less obvious ways in | SSRF, mass assignment, answers that say too much, two buyers for the last seat, forgotten versions |
| Safe from slips | confirm or undo for dangerous buttons, no lost work |
| Comfort for users | command palette, bulk actions, filters, shortcuts, first run |
| Signs that AI built it | glowing blobs, sparkles, empty words, made-up numbers |

The comfort checks and the signs that AI built it are rated Low and never block a launch. The one exception is made-up numbers, because those mislead people.

The full list is in [`checklist.md`](skills/gatekeeper/references/checklist.md). [`owasp.md`](skills/gatekeeper/references/owasp.md) maps the checks to three OWASP lists: the Top 10:2025, the API Security Top 10 2023 and the Top 10 for LLM Applications 2026.

## Install

**Claude Code**: run these two commands in your terminal.

    claude plugin marketplace add thespearknight/gatekeeper
    claude plugin install gatekeeper@thespearknight-skills

Start a new session and type `/gatekeeper:gatekeeper`, or just ask "is this safe to launch?". To get a newer version later: `claude plugin update gatekeeper@thespearknight-skills`.

Without the plugin system, copy `skills/gatekeeper` into `~/.claude/skills/`, or run `npx skills add thespearknight/gatekeeper`.

**Claude app**: zip the folder `skills/gatekeeper` and upload it where you manage your skills.

## No Claude? Use the tick list

[`CHECKLIST.md`](CHECKLIST.md) has all 117 checks as yes-or-no questions. Go through it yourself, or give the file to the AI tool that built your app and say:

> Go through this checklist for my app. Answer each question with yes, no, not applicable or could not check, and show the file and line that proves it. Start with part 1. Change nothing yet.

## Use

Ask for it in your own words:

> Run gatekeeper on this project.
>
> Is this app safe to launch?
>
> Run a quick gatekeeper check.
>
> Run gatekeeper again and show what is fixed.

The two scripts also run without an assistant. They need Python 3.8 or newer and nothing else:

    python3 -I skills/gatekeeper/scripts/scan.py path/to/project
    python3 -I skills/gatekeeper/scripts/live_check.py https://your-site.example

A script hit is a place to look, not a proven problem. The judging is the assistant's job, and yours.

## Good to know

- **Only check projects that you own or may test.** The live check sends ordinary page requests: no logins, no forms, no attack strings.
- **Privacy.** `scan.py` looks up package names and versions at npm, PyPI, NuGet and osv.dev. Use `--no-net` if your package names are private. Your code is never sent by the scripts. Secrets are masked in the output.
- **Keep reports private.** A report lists open holes. The `.gitignore` here leaves them out.
- **It is not a hacking tool.** It does not guess passwords, submit forms, send attacks or load a site with traffic.
- **It lowers risk. It does not prove that a project is safe.** For money, health or a lot of personal data, also ask a human security tester.

## Test

    python3 tests/test_scan.py

It builds a small app with planted holes and a clean one, and checks that the scan finds the first and stays quiet on the second.

## Licence

MIT. See [LICENSE](LICENSE).
