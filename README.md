<img src=".claude-plugin/icon.png" alt="Gatekeeper icon: a gate with a keyhole" width="120">

# Gatekeeper

**Gatekeeper checks your app before it goes live and tells you what could go wrong.** It reads the code, the Git history, the settings and the live site, then works through 117 checks and shows proof for each result. You get a clear verdict, a list of problems in plain words with the worst first, and a fix for each one.

It is made for apps, websites, portals, tools and automations built with AI. An AI-built app can look finished and run well in the browser while the login check, the backup or the spending limit is still missing. Gatekeeper looks for those gaps.

It works as a skill in Claude and in other AI assistants that can read `SKILL.md` files.

## How it works

1. **Finds the whole project:** the code, live address, hosting settings, database and logs.
2. **Works out what kind of project it is,** such as a website, portal, desktop app or automation. If a check does not apply, it says why.
3. **Runs two scripts.** The first looks for exposed keys (in the code and in old Git commits), risky code, and packages that are fake or have known security holes. The second looks at the live site: HTTPS, security headers, cookies, and private files that anyone can open.
4. **Goes through all 117 checks by reading the code.** Each check gets Pass, Fail, Not applicable or Couldn't check. A Pass or Fail comes with proof: the file and line, the setting, or the server's response. A script result alone never counts as a problem.
5. **Ranks the problems** by how much harm they could do: Critical, High, Medium or Low.
6. **Gives a verdict:**
   - **FAIL**: there is a serious problem. Do not launch yet.
   - **NOT PROVEN**: nothing serious was found, but something important could not be checked.
   - **CONDITIONAL PASS**: only smaller problems are left, and you have accepted them with a date to fix each one.
   - **PASS**: ready to launch.
7. **Fills in a feature card:** Yes or No for 20 features that people expect from a good app.
8. **Suggests fixes and waits for you.** Nothing changes until you say yes. Then it fixes one thing at a time and checks each fix. It can add the missing features in the same way.

## When to use it

- **Before launch:** find out what to fix before real users arrive.
- **Before you sell or hand over a project:** give your client a clear report with proof.
- **After a big change:** make sure the change did not create a new problem.
- **Before you take payments or personal data:** check prices, payment status, privacy and backups.
- **When someone else wrote the code:** see what a freelancer or an AI really delivered.
- **When you are not a security expert:** each problem tells you what could happen, where it is and what to do.

## What a result looks like

This example is made up:

```
Booking portal: FAIL
Pass 66, Fail 6, Not applicable 35, Couldn't check 10

1. [Critical] Anyone can read other people's bookings
   What could happen: a customer changes the number in the web address and
   sees other customers' names and phone numbers.
   Where: api/bookings.js, line 24
   Fix: only return bookings that belong to the signed-in user (about 10 minutes)

2. [High] No backup of the database
   ...

Couldn't check: the payment webhook. I need access to the payment settings.
Next: fix problem 1, turn on backups, then run the check again
```

This is the scan script running on a small demo app that has security mistakes in it on purpose:

![Scan results listing possible problems, each with its check number, file and line](assets/scan.png)

## What it checks

The 117 checks are sorted into 17 groups:

| Group | Examples |
| --- | --- |
| Who can get in and see what | login checks on every route, row level security, access to other people's records |
| Doors people forget | open admin pages, public file storage, webhooks, security headers |
| Secrets and access | keys in code, in the browser and in old Git history, test logins |
| Mistakes AI makes | packages that do not exist, features that only look finished |
| Money and logic | prices changed in the browser, double payments, no spending limit |
| Apps that use AI | prompt injection, private data sent to AI companies |
| Data and law | backups, personal data in logs, privacy policy, licences |
| Running it | alerts, rollback, everything tied to one person's account |
| Accounts and data protection | password hashing, roles, CSRF, cookies, encryption |
| Works as promised | business rules, main journeys, forms, phones, accessibility |
| Code that lasts | unused code, error handling, linting, database changes |
| Fast and steady | load speed, paging, timeouts, what happens when a service fails |
| Release | production build, domain and DNS |
| Less obvious ways in | SSRF, mass assignment, responses that reveal too much, two buyers for the last seat, forgotten versions |
| Safe from slips | confirm or undo on risky buttons, no lost work |
| Comfort for users | quick search for actions, bulk actions, filters, shortcuts, first-time setup |
| Signs that AI built it | glowing blobs, sparkles, empty words, made-up numbers |

The last two groups, comfort and signs that AI built it, are rated Low and never block a launch. Made-up numbers are the one exception, because they mislead people.

See [`checklist.md`](skills/gatekeeper/references/checklist.md) for the full list. [`owasp.md`](skills/gatekeeper/references/owasp.md) shows how the checks match three lists of common security risks from OWASP: the Top 10:2025, the API Security Top 10 2023 and the Top 10 for LLM Applications 2026.

## The feature card

For any project with screens, you also get a report card with proof for each answer. This part of one is made up:

| No. | Feature | Answer | Proof, or what is missing |
| --- | --- | --- | --- |
| 4 | Debouncing | No | the search calls the server on every key |
| 9 | Autosave | Yes | `editor.js`, line 88 |
| 16 | Referral page | Not needed | this is an internal tool |
| 17 | Custom 404 page | No | unknown addresses show a blank page |

Say yes, and it adds the missing features one at a time, tries each one, and shows you the card again. The card covers optimistic updates, skeleton loaders, loading and empty states, debouncing, throttling, command palette, steady menu, keyboard shortcuts, autosave, bulk actions, form validation, reusable tables, filters, plan labels, onboarding questions, referral page, 404 page, mobile layout, protection for risky actions and error recovery. See [`features.md`](skills/gatekeeper/references/features.md) for what counts as a Yes.

A missing feature does not block the launch by itself.

## Install

**Claude Code:** run these two commands in your terminal.

    claude plugin marketplace add thespearknight/gatekeeper
    claude plugin install gatekeeper@thespearknight-skills

Then start a new session and type `/gatekeeper:gatekeeper`, or just ask "is this safe to launch?". To update it later, run `claude plugin update gatekeeper@thespearknight-skills`.

If you do not use plugins, copy `skills/gatekeeper` into `~/.claude/skills/`, or run `npx skills add thespearknight/gatekeeper`.

**Claude app:** zip the `skills/gatekeeper` folder and upload it on the page where you manage your skills.

## No Claude? Use the checklist

[`CHECKLIST.md`](CHECKLIST.md) has all 117 checks as yes-or-no questions. You can go through it yourself, or give the file to the AI tool that built your app and say:

> Go through this checklist for my app. Answer each question with yes, no, not applicable or could not check, and show the file and line that proves it. Start with part 1. Change nothing yet.

## How to use it

Ask in your own words, for example:

> Run gatekeeper on this project.
>
> Is this app safe to launch?
>
> Run a quick gatekeeper check.
>
> Run gatekeeper again and show what is fixed.
>
> Show me the gatekeeper report card and add the missing features.

You can also run the two scripts on their own. They only need Python 3.8 or newer:

    python3 -I skills/gatekeeper/scripts/scan.py path/to/project
    python3 -I skills/gatekeeper/scripts/live_check.py https://your-site.example

The scripts show you where to look. You or your assistant still have to check whether each result is a real problem.

## Good to know

- **Only check projects you own or have permission to test.** The live check sends simple page requests and tries a few common addresses where private files get left open. It does not log in, submit forms or send attacks.
- **Privacy.** `scan.py` looks up package names and versions at npm, PyPI, NuGet and osv.dev. If your package names are private, add `--no-net` to turn this off. The scripts never send your code anywhere, and they mask secrets in the results.
- **Keep reports private.** A report lists security problems that are still open. This repo's `.gitignore` keeps reports out of Git.
- **It is not a hacking tool.** It does not guess passwords, send attacks or flood a site with traffic.
- **It lowers your risk, but it cannot prove that a project is safe.** If your app handles money, health data or a lot of personal data, have a human security tester check it too.

## Test

    python3 tests/test_scan.py

The test makes two small apps: one with security mistakes added on purpose, and one without. The scan must find the mistakes in the first and report nothing in the second.

## Licence

MIT. See [LICENSE](LICENSE).
