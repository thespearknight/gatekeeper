# The feature card: 20 features people expect

Use this for any project with screens. Give every feature one answer:

- **Yes**: it is there and it works. Name the file and line, or the screen where you saw it.
- **No**: it is missing, only half done, or only looks finished. Say what is missing.
- **Not needed**: this project has no use for it. Give the reason. Never use this to hide a No.
- **Couldn't check**: say what is missing to check it.

If a feature is needed in several places, it is a Yes only when all the important places have it. Otherwise it is a No, with the list of places that lack it.

The card does not change the verdict. The checks named on the right do that. A feature can be missing without any check failing.

| No. | Feature | Yes means | Not needed when | Checks |
| --- | --- | --- | --- | --- |
| 1 | Optimistic updates | Small, safe actions show their result at once, and go back with a message if the server says no. Never for payments or deletes. | Nothing is changed by the user, or every action needs a confirmed answer first | 55 |
| 2 | Skeleton loaders | Screens that load data show the shape of the content while they wait, without the page jumping. | Everything appears at once | 55, 69 |
| 3 | Loading and empty states | Every screen with data says that it is loading, and an empty one says what to do next. | No screen loads or lists data | 55 |
| 4 | Debouncing | Search and autosave wait until typing stops before they call the server. | Nothing calls the server while someone types | 70 |
| 5 | Throttling | Scrolling, dragging and resizing do their work only at set intervals. The server has its own limit as well. | No such events do any work | 70, 4 |
| 6 | Command palette | One shortcut opens a search for pages and actions, and it shows only what this person may do. | The app has only a few screens | 90, 46 |
| 7 | Steady sidebar or main menu | It stays in place, shows where you are, and folds away on a phone. | One page only | 91, 57 |
| 8 | Keyboard shortcuts | Daily tasks have shortcuts, a list shows them, and they stay off while someone types. | People use it rarely, or only on a phone | 95, 58 |
| 9 | Autosave | Long forms and editors keep a draft and show that it is saved. | No long input | 89 |
| 10 | Bulk actions | People can select several records and act once. The server checks each record. | Nobody handles many records | 92, 46, 88 |
| 11 | Smart form validation | The message appears beside the field, says how to fix it, and keeps what was typed. The server checks too. | No forms | 53, 5 |
| 12 | Reusable data table | Lists share one component for sorting, paging and empty state. | Fewer than two lists | 93, 66, 71 |
| 13 | Advanced filters | Long lists can be searched, filtered and reset, and the filter stays after a refresh. | No long lists | 94, 6 |
| 14 | Plan labels | People see which plan they are on and what it includes. The server enforces the limits. | No plans or tiers | 31 |
| 15 | Onboarding questions | A few useful questions at the start, all of which can be skipped. | Nothing changes with the answers | 96, 37 |
| 16 | Referral page | A personal link, clear terms and a visible status. The server counts the referrals. | The owner does not want referrals | 97, 31 |
| 17 | Custom 404 page | An unknown address shows a helpful page with a way back, and the server answers with status 404. | No web addresses, such as a desktop app | 56 |
| 18 | Mobile layout | Nothing is cut off at 360 px width, and buttons are big enough for a thumb. | It never runs on a small screen | 57 |
| 19 | Protection for risky actions | Delete, pay and send-to-all say what will happen and ask first, or can be undone. | No such actions | 88 |
| 20 | Error recovery | When something fails, people see a clear message and a way to try again, and nothing they typed is lost. | Nothing can fail, such as one plain page | 62, 73 |

## Adding what is missing

1. Show the card first. Then list each No with the work it needs and a rough effort, most useful first.
2. Ask one question: add all of them, or only some? If the owner already asked for the missing features to be added, that is the yes. Do not ask again.
3. Never add a "Not needed" feature just to get a full card. Referral pages, plans and onboarding questions change the business, so ask what the owner wants before building them.
4. Work on a branch or a copy, one feature at a time. Use the project's own components and style, and add no new package if a few lines will do.
5. After each feature, run the project's tests, try the feature, and repeat the checks named on the right. A command palette that shows admin actions to everyone is worse than none.
6. Show the card again, with the old and the new answer side by side. A feature turns into a Yes only after you have seen it work.
7. Going live needs its own yes from the owner.
