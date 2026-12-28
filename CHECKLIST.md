# Launch checklist for AI-built apps

117 yes-or-no questions. Tick a box only when you have **seen the proof** yourself. The AI saying so is not enough.

- If a question does not apply to your app, write **not applicable** and the reason.
- **If any answer in part 1 is "no", do not launch yet.**
- Do risky tests on a copy with made-up data, so you never break the live app. Only check apps you own.
- Ticking every box lowers your risk, but no app is ever 100% safe.

To see what each question means and what counts as a pass, open [`checklist.md`](skills/gatekeeper/references/checklist.md). The numbers are the same.

## Part 1: the 20 that matter most

- [ ] **1** Do database rules let each person reach only their own rows? (Supabase, Firebase)
- [ ] **2** Does every private page and API route refuse people who are not logged in?
- [ ] **3** Does the server decide role, price and user, and never trust what the browser sends?
- [ ] **6** Do database queries use parameters, instead of joining text together?
- [ ] **9** If someone changes the number in a web address, do they still see only their own records?
- [ ] **19** Does your server check the signature of every incoming webhook?
- [ ] **20** Are there no keys in the code, in the browser or in old Git commits?
- [ ] **21** Are all test logins, sample accounts and "skip login" switches gone?
- [ ] **25** Is everything real: no dummy data, no hidden errors, no feature that only looks finished?
- [ ] **28** Does the server work out the price, and is an order marked as paid only when the payment company confirms it?
- [ ] **35** Are data and code backed up, and have you tried a restore?
- [ ] **43** Are passwords stored with Argon2id, bcrypt or scrypt?
- [ ] **46** Is it written down who may do what, and does the server enforce it for every role?
- [ ] **50** Did you work out a few cases by hand, and does the app give the same results?
- [ ] **52** Do your main journeys work from start to finish, and is the data still there after a refresh?
- [ ] **59** Have payments, email, messages and maps been tested with the real accounts?
- [ ] **74** Does the real production build run without errors, and did you open and use it?
- [ ] **77** Does the server save only the fields it expects, so nobody can add "role: admin"?
- [ ] **78** Is it impossible for anything people type or upload to run as code on your server?
- [ ] **79** Does the server send only the fields this person is allowed to see?

## Part 2: the other 97

### Who can get in and see what

- [ ] **4** Is there a limit on tries for login, codes, sign-up and anything that costs money?
- [ ] **5** Does the server check everything people type, and is it always shown as plain text?
- [ ] **7** Can only your own sites call your private API? (CORS)
- [ ] **8** Is HTTPS forced everywhere? For a desktop app: is the installer signed?

### Doors people forget

- [ ] **10** Are debug mode, error details and test pages off on the live site?
- [ ] **11** Do public forms that save or send something have a bot check?
- [ ] **12** Do you keep a log of who changed money or access, or deleted something?
- [ ] **13** Are photos, ID proofs and invoices in private storage? Is data on a lost laptop protected?
- [ ] **14** Does the server itself keep others out of admin pages, even if they find the address?
- [ ] **15** Are all packages up to date and free of known holes?
- [ ] **16** Are uploads checked for type and size, renamed, and unable to run?
- [ ] **17** Has someone who did not write the code reviewed its security?
- [ ] **18** Are the security headers set on pages with logins and forms?

### Secrets and access

- [ ] **22** Do reset and invite links work only once, expire soon, and never reveal who has an account?
- [ ] **23** Have old staff, freelancers and tools lost access? Is two-step login on?

### Mistakes AI makes

- [ ] **24** Does every package really exist, and is it the one you meant?
- [ ] **26** Do tests run before each release, so a fix cannot break something else without you noticing?
- [ ] **27** Does an AI agent always have to ask before it goes live, deletes, pays or messages customers?

### Money and logic

- [ ] **29** Does a double click or a repeated request create only one order or payment?
- [ ] **30** Is there a spending limit or alert on AI, SMS, maps and cloud?
- [ ] **31** Does the server control trials, coupons, referrals and paid features, not only the screen?

### When the app uses AI

- [ ] **32** If your app uses AI: is it protected against text from users or web pages that tries to make it break its rules?
- [ ] **33** Do people know which of their data goes to which AI company?
- [ ] **34** Do AI answers about money, health or law show a source, or does a person check them first?

### Data and law

- [ ] **36** Are passwords, codes and personal details kept out of logs and analytics?
- [ ] **37** Is there a privacy page, consent where needed, and a real way to delete an account?
- [ ] **38** Do licences and hosting plans allow your use? (Free plans often forbid business use.)

### Running it

- [ ] **39** Does someone get a message when the app breaks or is attacked?
- [ ] **40** Can you go back to the last good version within minutes?
- [ ] **41** Is there a second owner or a recovery plan for domain, hosting, code and database?
- [ ] **42** Could another person run, release and restore the app from your notes?

### Accounts and data protection

- [ ] **44** Is the app protected against other websites acting as a logged-in user? (CSRF)
- [ ] **45** Are login cookies protected, and does logout really end the session?
- [ ] **47** Does the app's database account have only the rights it needs?
- [ ] **48** Is sensitive data encrypted while it is sent, in the database and in backups?
- [ ] **49** Do test and live have separate keys and data, and are all live settings in place?

### Works as promised

- [ ] **51** Does every button, link, form and menu do what it says?
- [ ] **53** Do forms cope with empty, wrong, very long and unusual input?
- [ ] **54** Do sign-up, login, logout, reset and an expired session all work?
- [ ] **55** Does each screen have a loading, empty, success and error state?
- [ ] **56** Do back, refresh and shared links work, and do private links ask for the login first?
- [ ] **57** Does it work on a small phone, a tablet and a desktop, in Chrome, Safari and Firefox?
- [ ] **58** Can people use it with the keyboard alone and with a screen reader?

### Code that lasts

- [ ] **60** Is unused code and every unused package gone?
- [ ] **61** Are there no localhost addresses, placeholder texts or fixed prices in the code?
- [ ] **62** Is there a plan for every call that fails, and does a failed security check always mean "no"?
- [ ] **63** Are console.log lines and test helpers gone?
- [ ] **64** Do the linter and type check run without serious errors?
- [ ] **65** Do names and folders say what things are?
- [ ] **66** Are screens, server code and business rules kept apart, with no copied code?
- [ ] **67** Are database changes saved as files, tried on a copy, and reversible?

### Fast and steady

- [ ] **68** Are pictures, fonts and scripts small enough for mobile data?
- [ ] **69** Is the main content visible within 2.5 seconds on a phone?
- [ ] **70** Are there no repeated or needless requests and queries?
- [ ] **71** Does every list, search and export have a limit?
- [ ] **72** Do calls to other services time out, and can a retry never pay twice?
- [ ] **73** When a service or the network fails, do people see a clear message, and is nothing lost?

### Release

- [ ] **75** Is your own domain set up, with automatic renewal and no old records left?

### Less obvious ways in

- [ ] **76** Is your server protected against strangers making it open an address they choose? (SSRF)
- [ ] **80** If two people take the last seat or use the same coupon at the same moment, does only one of them get it?
- [ ] **81** With Google login: are return addresses fixed and emails verified? Are your links unable to send people to unknown sites?
- [ ] **82** Does the app keep working when someone sends one huge or slow request?
- [ ] **83** Are old versions, preview links and test sites closed or protected?
- [ ] **84** Can only the right people change what goes live, and are the build tools fixed to a set version?
- [ ] **85** Do you check data from other services and from AI before you use it?
- [ ] **86** If your app uses AI: would it be harmless if its hidden instructions leaked, and do people see only their own documents?
- [ ] **87** Does the database itself refuse duplicates, missing values and impossible numbers?

### Safe from slips

- [ ] **88** Do delete, pay and send-to-all either ask first and say exactly what will happen, or let people undo it?
- [ ] **89** Is unfinished work kept when someone leaves the page, and are two people stopped from overwriting each other's changes?

### Comfort for users

A "no" here never blocks the launch. If your app is small, skip what it does not need.

- [ ] **90** In an app with many screens, can people jump to a page or action by typing? (Command palette)
- [ ] **91** Does the main menu stay in one place and show where you are?
- [ ] **92** Can people select several records and act on them at once?
- [ ] **93** Do all lists look the same, and do sorting and paging work the same way?
- [ ] **94** Can people search and filter long lists, and does the filter stay after a refresh?
- [ ] **95** Do everyday tasks have keyboard shortcuts, and can people look them up?
- [ ] **96** Is the first-time setup short, and can people skip the questions?
- [ ] **97** If you want people to recommend your app: is there a referral page with clear terms?

### Signs that AI built it

These are mostly a matter of taste, so a "no" does not block the launch. The exception is 115, because made-up numbers mislead people.

- [ ] **98** Do arrows appear only on buttons that lead somewhere, not on all of them?
- [ ] **99** Was the background colour chosen for your brand, not just the usual cream?
- [ ] **100** Are headlines free of single words set in italics for effect?
- [ ] **101** Are decorative sparkles gone?
- [ ] **102** Are there no glowing blobs behind the content?
- [ ] **103** Do headings stand on their own, without a tiny label above each one?
- [ ] **104** Is every badge such as "Now in beta" true and useful?
- [ ] **105** Do you show the real product instead of three icons in three cards?
- [ ] **106** Do coloured lines beside cards mean something, or have they been removed?
- [ ] **107** Does a blinking dot appear only when it shows a real live status?
- [ ] **108** Are sections numbered only where the order matters?
- [ ] **109** Have rows of words with dots between them been replaced by clear text?
- [ ] **110** Is the content visible at once, without everything fading in?
- [ ] **111** Are there no cards inside cards?
- [ ] **112** Does the headline font fit your brand and read well?
- [ ] **113** Is typewriter-style text used only for code and figures?
- [ ] **114** Can you read the headlines without letters touching?
- [ ] **115** Is every number, rating, logo and quote on the site real, with a source?
- [ ] **116** Is the text written in normal sentences, not in two-word fragments?
- [ ] **117** Have empty words like "seamless" been replaced by what the product really does?
