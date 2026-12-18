# Insight Dashboard Monitoring

## Pin the account and the numbers before building

- Name the exact account each dashboard tracks, with its handle or channel name and its account or channel ID when the platform shows one. A personal profile, a Page and a second channel under the same login are different accounts, and a dashboard pointed at the wrong one reads as broken even when it refreshes on time.

- Confirm the pinned account from the source itself at build time and at every refresh. Stop and keep the last good snapshot when the active account does not match, rather than writing another account's numbers into the dashboard.

- List the numbers the user actually watches before building, such as views, likes, comments, subscribers or followers, earnings and the per post breakdown. Build the dashboard around those numbers first, and keep it monitoring only when the user asked for monitoring only, with no generate, post or edit features added.

- Show the account name, the last refresh time and the source of the current snapshot on the dashboard itself. The user should be able to tell at a glance whose numbers these are, how old they are and where they came from.

## Read from the source that actually has the numbers

- Test the read path for every headline number before calling the dashboard done. A public post page often hides views and likes that the platform's own studio or insights view shows, so an empty headline number usually means the wrong source, not a zero.

- Prefer the platform's authenticated insights view or connector read for per post views, likes and earnings, and use public pages only for what they reliably show. Record which source supplied each number when sources disagree, and keep one consistent source per number across refreshes so trends stay comparable.

- Treat a missing or unreadable number as unknown, never as zero. Show it as not readable yet with the reason in plain words, such as a consent or eligibility step the platform still requires, and set a quiet check that reports only when it becomes readable instead of leaving the user to poll it.

- Keep numbers at the level they were read. A channel or account total does not describe one post, and an abbreviated figure such as 1.3 thousand stays labelled as abbreviated rather than being stored as an exact count.

- Parse the count formats the platform actually writes, in every language the account may render, before trusting a refresh. Cover singular and plural labels, spelled out scales such as thousand and million, local abbreviations, and decimal commas as well as decimal points. Test the parser on saved examples that include the awkward cases, such as a single subscriber and a four digit view count written as a decimal thousand.

- Never drop a post from the dashboard because one of its numbers failed to parse. Keep the row with that number marked unknown, keep the raw text the source showed for diagnosis, and let the next refresh fill it in. A silently missing post reads to the user as a deleted post and drags every total and trend down with it.

## Refresh on schedule without pinging the user

- Wire the auto update the user asked for at build time, at the cadence they named or the fastest cadence that reliably succeeds when they asked for the fastest possible, and state the cadence and next refresh on the dashboard. A dashboard that only updates when the user complains is not auto updating.

- Never let a scheduled refresh start a fresh sign in or trigger a verification prompt on the user's phone. Read authenticated insights only from a session that is already signed in as the pinned account, and fall back quietly to public data when that session is gone or asks for verification.

- Merge a partial fallback into the last good snapshot instead of blanking it. Keep the last authenticated numbers, mark the snapshot source and age honestly, and let the next successful authenticated read replace them.

- Disable the authenticated path entirely and say so if verification prompts recur after the fallback is in place. One stray prompt is a bug to fix, and a repeating prompt is a path to retire.

- Report at the cadence the user set, including no change results when they asked for every check to be reported. Keep silent checks silent, and surface a refresh failure only when the numbers will go stale or the user must act.

- Treat the fastest interval as the fastest one that still succeeds, not the fastest one that can be scheduled. When several dashboards refresh on a short cadence, stagger them by more than one refresh takes to run, and never run a redesign or rebuild of a dashboard at the same moment as its scheduled refresh. Concurrent builds and refreshes compete for the same worker slots, and the refreshes are the ones that time out.

- When a refresh times out waiting to start, keep the last good snapshot, let the next scheduled slot retry, and do not stack manual retries on top of the queue. If start timeouts recur across dashboards, widen the stagger or lengthen the interval for the affected dashboards and tell the user the cadence changed and why, instead of reporting a fast cadence that keeps failing.

## Keep derived numbers fresh with every snapshot

- Recompute every derived number in the same write that updates its inputs, including totals, averages per post, rankings and trend deltas. An average left over from the previous snapshot is the first stale number the user spots.

- Compute a total or average from the per post numbers when the platform total is unreadable, and label it as computed from the posts shown. Say how many posts the average covers.

- Add newly published posts to the tracked set at the next refresh, and check the post count against the account before reporting totals. A dashboard still counting yesterday's posts understates every total and average.

- Reconcile the tracked set by each post's stable ID, and treat a post missing from one refresh as not seen in that read, not as deleted. A partial read keeps the post's last known numbers and marks them as carried over, so totals never plunge because a page loaded halfway. Move a post out of the active totals only when the source confirms it is deleted or private, and keep removed posts listed separately so their history stops polluting the active trend.

- Keep a short snapshot history with timestamps so change since the last refresh is real arithmetic, not a guess. Fast moving numbers can jump between two reads minutes apart, so report the read time with the number.

## Verify before calling it done

- Open the finished dashboard and check it shows current values for the headline numbers, for the pinned account, with a fresh timestamp. A successful build or a displayed card does not prove the numbers are readable.

- Trigger or wait for one real refresh cycle and confirm the timestamp advances and every derived number still matches its inputs after the write. Tell the user plainly which numbers still cannot be read and why, instead of presenting an empty dashboard as finished.

- After changing the cadence or redesigning several dashboards at once, verify one full cycle of every dashboard at the new schedule before reporting the new cadence as working. A created schedule and a finished redesign do not prove the refreshes survive running side by side, and the first crowded cycle is where start timeouts show up.

- When the user reports a stale, empty or missing number, check the account pin, the read source, the count parser, the tracked set reconciliation and the derived number recompute before rebuilding anything. Those causes cover most dashboard complaints, and each has a different fix.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page and professional profile post metrics and managed Page insights.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for owned post insights, account insights and metric definitions.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for profile, post and account insights.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube Studio](https://studio.youtube.com/) for channel and per video views, likes and subscribers that public pages may not show. Carry the exact channel name and ID into `browser.browse`, verify the active channel before reading, and return each figure with the page it came from.

- Open a network's own analytics through `browser.browse` when no connector covers that network or measure. Give the task the exact account, the numbers needed and the no fresh sign in rule for scheduled refreshes, and have it report which numbers were unreadable.

## Alternatives for better results

- Pair the dashboard with a short written readout at the user's chosen cadence when they want the story behind the numbers, keeping the dashboard itself as the always current record.

- Track one lane per dashboard when accounts, cadences or read paths differ, so one platform's consent problem never blocks or blanks another lane's numbers.
