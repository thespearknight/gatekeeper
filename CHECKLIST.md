# Launch checklist for AI-built apps

117 yes-or-no questions. Tick a box only when you have **seen the proof**, not because the AI said so.

- **Not applicable** is fine. Write down why.
- **A "no" in part 1 means: do not launch yet.**
- Test with made-up data on a copy, never by breaking the live app. Check only apps that you own.
- All boxes ticked lowers your risk. It does not make an app 100% safe.

What each question means and what counts as a pass: [`checklist.md`](skills/gatekeeper/references/checklist.md). The numbers are the same.

## Part 1: the 20 that matter most

- [ ] **1** Do database rules let each person reach only their own rows? (Supabase, Firebase)
- [ ] **2** Does every private page and API route refuse people who are not logged in?
- [ ] **3** Does the server decide role, price and user, and never trust what the browser sends?
- [ ] **6** Are database queries built with parameters, never by gluing text together?
- [ ] **9** If someone changes the number in an address, do they still see only their own records?
- [ ] **19** Is the signature of every incoming webhook checked?
- [ ] **20** Are there no keys in the code, in the browser or in old Git commits?
- [ ] **21** Are all test logins, sample accounts and "skip login" switches gone?
- [ ] **25** Is nothing faked: no dummy data, no hidden errors, no feature that only looks finished?
- [ ] **28** Does the server work out the price, and only the payment company's answer mark it as paid?
- [ ] **35** Are data and code backed up, and have you tried a restore?
- [ ] **43** Are passwords stored with Argon2id, bcrypt or scrypt?
- [ ] **46** Is it written down who may do what, and does the server enforce it for every role?
- [ ] **50** Did you calculate a few cases by hand, and does the app give the same result?
- [ ] **52** Do your main journeys work from start to finish, and is the data still there after a refresh?
- [ ] **59** Have payments, email, messages and maps been tested with the real accounts?
- [ ] **74** Does the real production build run without errors, and did you open and use it?
- [ ] **77** Does the server save only the fields it expects, so nobody can add "role: admin"?
- [ ] **78** Can nothing that people type or upload ever run as code on your server?
- [ ] **79** Does the server send only the fields that this person may see?

## Part 2: the other 97

### Who can get in and see what

- [ ] **4** Is there a limit on tries for login, codes, sign-up and anything that costs money?
- [ ] **5** Is everything people type checked on the server and shown as plain text?
- [ ] **7** Can only your own sites call your private API? (CORS)
- [ ] **8** Is HTTPS forced everywhere? For a desktop app: is the installer signed?

### Doors people forget

- [ ] **10** Are debug mode, error details and test pages off on the live site?
- [ ] **11** Do public forms that save or send something have a bot check?
- [ ] **12** Do you keep a log of who changed money, access or deleted things?
- [ ] **13** Are photos, ID proofs and invoices in private storage? Is data on a lost laptop protected?
- [ ] **14** Does the server, not just a hidden button, keep others out of admin pages?
- [ ] **15** Are all packages up to date and free of known holes?
- [ ] **16** Are uploads checked for type and size, renamed, and unable to run?
- [ ] **17** Has someone who did not write the code reviewed its security?
- [ ] **18** Are the security headers set on pages with logins and forms?

### Secrets and access

- [ ] **22** Do reset and invite links work once, expire soon, and not reveal who has an account?
- [ ] **23** Have old staff, freelancers and tools lost access? Is two-step login on?

### Mistakes AI makes

- [ ] **24** Does every package really exist, and is it the one you meant?
- [ ] **26** Do tests run before each release, so that a fix cannot quietly break something else?
- [ ] **27** Is it impossible for an AI agent to go live, delete, pay or message customers without asking?

### Money and logic

- [ ] **29** Does a double click or a repeated request create only one order or payment?
- [ ] **30** Is there a spending limit or alert on AI, SMS, maps and cloud?
- [ ] **31** Are trials, coupons, referrals and paid features controlled by the server, not only by the screen?

### When the app uses AI

- [ ] **32** If your app uses AI: can text from users or web pages not make it break its rules?
- [ ] **33** Do people know which of their data goes to which AI company?
- [ ] **34** Do AI answers about money, health or law show a source or go through a person?

### Data and law

- [ ] **36** Are passwords, codes and personal details kept out of logs and analytics?
- [ ] **37** Is there a privacy page, consent where needed, and a real way to delete an account?
- [ ] **38** Do licences and hosting plans allow your use? (Free plans often forbid business use.)

### Running it

- [ ] **39** Does somebody get a message when the app breaks or is attacked?
- [ ] **40** Can you put back the last good version in minutes?
- [ ] **41** Is there a second owner or a recovery plan for domain, hosting, code and database?
- [ ] **42** Could another person run, release and restore the app from your notes?

### Accounts and data protection

- [ ] **44** Is it impossible for another website to press buttons in the name of a logged-in user?
- [ ] **45** Are login cookies protected, and does logout really end the session?
- [ ] **47** Does the app's database user have only the rights it needs?
- [ ] **48** Is sensitive data encrypted on the way, in the database and in backups?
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
- [ ] **62** Is there a plan for every failed call, and does a failed security check mean "no"?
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
- [ ] **72** Do calls to other services time out, and do retries never pay twice?
- [ ] **73** Does the app stay clear and lose nothing when a service or the network fails?

### Release

- [ ] **75** Is your own domain set up, renewing by itself, with no old records left?

### Less obvious ways in

- [ ] **76** Can nobody make your server open an address of their choice? (SSRF)
- [ ] **80** If two people take the last seat or use the same coupon at once, does only one win?
- [ ] **81** With Google login: are return addresses fixed and emails verified? Can links not send people to strange sites?
- [ ] **82** Can one huge or slow request not freeze the app?
- [ ] **83** Are old versions, preview links and test sites closed or protected?
- [ ] **84** Can only the right people and pinned tools change what goes live?
- [ ] **85** Is data from other services and from AI checked before you use it?
- [ ] **86** If your app uses AI: would it be harmless if its hidden instructions leaked, and does it show people only their own documents?
- [ ] **87** Does the database itself refuse doubles, missing values and impossible numbers?

### Safe from slips

- [ ] **88** Do delete, pay and send-to-all ask first and say exactly what will happen, or can they be undone?
- [ ] **89** Is typed work kept when someone leaves the page, and does a second person's save not wipe out the first?

### Comfort for users

A "no" here never blocks the launch. Skip what your app is too small to need.

- [ ] **90** In an app with many screens, can people jump to a page or action by typing? (Command palette)
- [ ] **91** Does the main menu stay in one place and show where you are?
- [ ] **92** Can people select several records and act on them at once?
- [ ] **93** Do all lists sort, page and look the same way?
- [ ] **94** Can long lists be searched and filtered, and does the filter survive a refresh?
- [ ] **95** Do daily tasks have keyboard shortcuts that people can look up?
- [ ] **96** Is the first run short, with questions that can be skipped?
- [ ] **97** If you want recommendations: is there a referral page with clear terms?

### Signs that AI built it

Matters of taste, so a "no" does not block the launch. The exception is 115: made-up numbers mislead people.

- [ ] **98** Do arrows appear only on buttons that lead somewhere, not on all of them?
- [ ] **99** Was the background colour chosen for your brand, not just the usual cream?
- [ ] **100** Are headlines free of the single word in italics?
- [ ] **101** Are the little sparkles gone?
- [ ] **102** Are there no glowing blobs behind the content?
- [ ] **103** Do headings stand without a tiny label above each one?
- [ ] **104** Is every badge such as "Now in beta" true and useful?
- [ ] **105** Do you show the real product instead of three icons in three cards?
- [ ] **106** Do coloured lines beside cards mean something, or are they gone?
- [ ] **107** Does a blinking dot show a real live status?
- [ ] **108** Are sections numbered only where the order matters?
- [ ] **109** Are rows of words with dots between them replaced by clear text?
- [ ] **110** Is the content visible at once, without everything fading in?
- [ ] **111** Are there no cards inside cards?
- [ ] **112** Does the headline font fit your brand and read well?
- [ ] **113** Are typewriter letters kept for code and figures?
- [ ] **114** Can headlines be read without letters touching?
- [ ] **115** Is every number, rating, logo and quote on the site real, with a source?
- [ ] **116** Is the text written in normal sentences, not in two-word bursts?
- [ ] **117** Are empty words like "seamless" replaced by what the product really does?
