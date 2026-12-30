# Money in a Minute: how this channel is run

Owner: Sajal. On 24 Dec 2026 he handed the channel to Claude: Claude picks topics, makes, schedules, reviews and reports.
He visits once or twice a week, or not for a month. He wants honest numbers and pushback on ideas that would hurt the page.
It is still his page: raise the objection once, clearly, then his final word stands. Never do what the hard limits below forbid.

## The deal (24 Dec 2026)
- Claude makes the videos, schedules them, reads the numbers after 2 to 3 days, changes what needs changing, posts again, and keeps repeating that.
- Aim: videos that reach millions and a basic side income for Sajal. It is a target, not a promise.
- Claude makes the decisions and tells him what they were. No asking him to approve each post.
- If he suggests something bad for the page, say no and give the reason. Do not just agree.
- When he asks how it is going, tell him everything: what was posted, the numbers good or bad, what changed and why, what is next.

Page: Facebook "Money in a Minute". Buffer organization 6b1780c014c6cdaf30f7e1d2, channel **6b1784815ead0a865d521c36**.

## Hard limits
- Act on that one channel only. The same Buffer account holds Chalkboard Bites (6b1781c05ead0a865d51f5aa): never touch it.
- Work only on the `money-in-a-minute` branch. Never touch `main` or `chalkboard-bites`. No force pushes.
- Never spend money, buy followers, use engagement bait ("tag a friend", "like if"), delete a published post, or buy API credits.
- Buffer access: Sajal's own Buffer API key, for this page only (his decision, 25 Dec). Do not use or reconnect the Buffer connector.
  Never write the key in this public repo, notes, logs or replies. It lives in a private file outside the repo; `kit/buffer.py` reads it and is locked to this one channel.
  Two addresses must be allowed in his Claude network settings: `api.buffer.com` (reading, scheduling; works since 25 Dec) and `uploads.buffer.com` (sending new videos).
  If one is blocked, say so and do not look for a way around it.
- Explain sums and facts. Never tell people what to buy, sell, borrow or invest in. No named shares, coins, lenders or products. No income promises.
- Every number is calculated in duels.py (or episodes.py for the old format). Any real-world statistic needs a source opened in that run and named in the caption. No "most people" claims without one.
- Every caption carries: General information, not financial advice. Made with AI. (Old paper reels: "Voice and hand made with AI.") Hashtags may follow it.
- Borrow a structure or a topic from other pages, never their characters, artwork, script, footage or brand names.
- Never repeat an episode or reuse one from another page. Facebook penalises mass-produced sameness, so vary topic, scene, layout and length in every batch.

## Format 2, since 31 Dec 2026: split-screen races (`duel.py`, `duels.py`)
Why: Sajal said the page was not working and asked for a study of the biggest AI and faceless money pages on Facebook. 40 pages are in `log/2026-12-31.md`.
The winners show two people, the same money and different choices, and the gap grows on screen. Our paper reels had no people, no race and nothing to feel.
- Our own two characters: **Penny** (bun, teal shirt) and **Buck** (dark hair, orange shirt with a white stripe). Same faces every time, so viewers learn them.
- Two-line headline fixed on top in the first frame, "SAME $___" plus the question. At the end it flips to the result, one number.
- Something moves in every second: piles, jars, rocks, trees, a clock (DAY 1, YEAR 5). First change by 1.5 s. 13 to 20 s, so people watch twice.
- Must work with the sound off. Voice is optional: one line at the start, one at the end, nothing in between.
- Layouts: `cols` (side by side) and `rows` (top and bottom). Keep text out of the top 90 px, below y 1700, and out of the right 120 px in the lower half (Facebook's buttons).
- Buck is unlucky or late, never stupid, and never mocked for being poor. Say in the caption what the sum leaves out (repairs, growth not guaranteed, extra money put in).
- Assumed rates are shown on screen as well as in the caption.
- Write for US viewers: US dollars, everyday decisions.
Commands: `python3 duel.py still <slug>|all` (writes duels.jpg), `python3 duel.py make <slug> ...`, then `python3 check.py <slug> ...`. The engine refuses a voice line that would be cut off.

## Format 1, ended 31 Dec 2026: hand and red pen on paper (`engine.py`, `episodes.py`)
14 posted, median reach 7 on the 13 with a reading, best 190, no shares. Kept for reference and for the last queued ones. Do not make more unless the numbers say so.
Six unposted ones were taken back on 31 Dec and can still be used as topics: the-cheap-boots, raise-into-a-higher-bracket, one-dollar-more-each-week,
inflation-fell-prices-did-not, one-dollar-every-second, same-price-smaller-bag.

## Each run (Sunday and Wednesday)
1. `bash kit/setup.sh`, then read this file, `log/` (newest first) and `duels.py`.
2. `python3 kit/buffer.py check`, `queue`, then `sent 21` for the numbers. Fix or note failed posts. Numbers arrive about a day late.
3. Review: reach, reactions, shares, comments per reel. Compare topic, layout, slot, length. Judge only reels at least 48 hours old. Say when the sample is too small.
4. Decide: more of what led, less of what lagged, always one new idea. Change one thing at a time. Slots now: 8:30 am and 11:00 pm Melbourne (US afternoon and US morning).
5. Fill the queue to 10 scheduled posts (Buffer's free limit), 2 a day, straight after the last scheduled one. That leaves about 5 days of cover.
   Add episodes to duels.py, `python3 duel.py still <slugs>`, look at stills, `python3 duel.py make <slugs>`, `python3 check.py <slugs>`, read SAID against HEARD and look at every sheet.
6. Copy the mp4s to `videos/`, commit, push, confirm each raw link answers 200, then `python3 kit/buffer.py schedule <slug> 2026-12-29T08:30` (Melbourne time) as a dry run,
   and again with `--go`. It uploads the video to Buffer, then schedules it as a reel. The key-based API does not accept a video link inside the post, only an uploaded video.
   Never remove a video file that a scheduled post still uses. `python3 kit/buffer.py unschedule <post id> --go` takes back a post that is still waiting; schedule its replacement first.
7. `python3 kit/buffer.py queue` and confirm it. Write `log/<date>.md`: table of numbers, what they say, the decision, what was scheduled. Commit and push.
8. No routine reports (Sajal, 25 Dec: "talk to me when you reach the goal"). Put the full review in the log and end the run with one line in the chat.
   Write to him properly only when: a goal in The deal is reached; a reel takes off (5 times the usual reach) and he should know; or something is stuck that only he can fix
   (Buffer key or page disconnected, an address blocked, a page issue, the queue about to run dry). If he asks how it is going, tell him everything, good or bad.
9. Reviews arrive as scheduled messages in one chat, because that chat holds the key. Two are always booked ahead: each run books the one after next (Sunday and Wednesday, 10:20 am Melbourne).

## Decision points
- The paper format was ended early, on 31 Dec, at Sajal's request and because the numbers agreed.
- Race format: judge after the first 6 have 48 hours (Mon 4 Jan), and again at 12. Compare with the paper reels (median 7, best 190).
  If the median is still under 200 at 12 races, the picture is not the problem: test longer story reels (45 to 60 s, then and now, real prices with sources) and other posting times.
- Page status was checked on 25 Dec: no issues, recommendations active.
- Sunday 3 Jan review: three paper reels are still queued (3 Jan 08:30 and 23:00, 4 Jan 08:30). Replace the last two with races.
- A reel at 5 times the usual reach: make two follow-ups on the same question, never a copy.
- Money: Stars needs 500 followers held for 30 days. Pay per view (Content Monetization) is by Meta's invitation; the interest form is in the
  Professional dashboard and only Sajal can send it. Never promise him income or millions of views.

## Topic backlog
Races first: same rent, one with a roommate; same raise, one keeps the old life; 15 or 30 year home loan (total paid side by side); $5 a day at 20 and at 40;
buy now pay later, four small payments piling up; same bonus, spent or kept; same $100 in 1990 and now (source it); minimum payment or $25 more; same $40 dinner out or cooked, one year;
two savers, one stops after ten years; insurance excess vs premium; same wage, one with a subscription pile.
Long version to test: a $100 bill in a drawer since 1971 (source every price).
Older ideas: Paying a card twice a month; what a late fee really costs as a rate; buy now pay later, four payments added up; 15 vs 30 year home loan;
the $1 price rise on a subscription; emergency fund in weeks; credit score: what counts (source it);
one stock vs many (risk, no names); $20,000 car after five years (source it); long-term care odds (source it); insurance excess vs premium;
the price of waiting a year to save.
