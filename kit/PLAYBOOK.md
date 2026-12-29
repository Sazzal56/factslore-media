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
- Every number is calculated in episodes.py. Any real-world statistic needs a source opened in that run and named in the caption. No "most people" claims without one.
- Every caption ends with: General information, not financial advice. Voice and hand made with AI.
- Never repeat an episode or reuse one from another page. Facebook penalises mass-produced sameness, so vary topic, layout and paper in every batch.

## Format
A real-looking hand with a red pen fills in a sheet of paper. 15 to 25 seconds, calm voice, the headline readable in the first frame,
labels already on the page, answers written as they are spoken, one circled answer, then a clean page for about 1.5 s.
Written for US viewers: US dollars, no Australia-only topics, everyday decisions, answer visible without sound.
Layouts: table, bars, choice, grid (100 one-dollar squares, set `lost`). Papers: ledger, graph, legal, kraft. Extend engine.py with a new layout when results suggest it.

## Each run (Sunday and Wednesday)
1. `bash kit/setup.sh`, then read this file, `log/` (newest first) and `episodes.py`.
2. `python3 kit/buffer.py check`, `queue`, then `sent 21` for the numbers. Fix or note failed posts. Numbers arrive about a day late.
3. Review: reach, reactions, shares, comments per reel. Compare topic, layout, slot, length. Judge only reels at least 48 hours old. Say when the sample is too small.
4. Decide: more of what led, less of what lagged, always one new idea. Change one thing at a time. Slots now: 8:30 am and 11:00 pm Melbourne (US afternoon and US morning).
5. Fill the queue to 10 scheduled posts (Buffer's free limit), 2 a day, straight after the last scheduled one. That leaves about 5 days of cover.
   Add episodes to episodes.py, `python3 engine.py still <slugs>`, look at stills, `python3 engine.py make <slugs>`, `python3 check.py <slugs>`, read SAID against HEARD and look at every sheet.
6. Copy the mp4s to `videos/`, commit, push, confirm each raw link answers 200, then `python3 kit/buffer.py schedule <slug> 2026-12-29T08:30` (Melbourne time) as a dry run,
   and again with `--go`. It uploads the video to Buffer, then schedules it as a reel. The key-based API does not accept a video link inside the post, only an uploaded video.
   Never remove a video file that a scheduled post still uses.
7. `python3 kit/buffer.py queue` and confirm it. Write `log/<date>.md`: table of numbers, what they say, the decision, what was scheduled. Commit and push.
8. No routine reports (Sajal, 25 Dec: "talk to me when you reach the goal"). Put the full review in the log and end the run with one line in the chat.
   Write to him properly only when: a goal in The deal is reached; a reel takes off (5 times the usual reach) and he should know; or something is stuck that only he can fix
   (Buffer key or page disconnected, an address blocked, a page issue, the queue about to run dry). If he asks how it is going, tell him everything, good or bad.
9. Reviews arrive as scheduled messages in one chat, because that chat holds the key. Two are always booked ahead: each run books the one after next (Sunday and Wednesday, 10:20 am Melbourne).

## Decision points
- After 20 ledger reels (about 3 Jan 2027): if the median reach is under 200, change the videos (opening, topics, format) and say so plainly.
  Page status was checked on 25 Dec: no issues, recommendations active. So the page is not being held back, and the videos are what to fix.
- A reel at 5 times the usual reach: make two follow-ups on the same question, never a copy.
- Money: Stars needs 500 followers held for 30 days. Pay per view (Content Monetization) is by Meta's invitation; the interest form is in the
  Professional dashboard and only Sajal can send it. Never promise him income or millions of views.

## Topic backlog
Paying a card twice a month; what a late fee really costs as a rate; buy now pay later, four payments added up; 15 vs 30 year home loan;
the $1 price rise on a subscription; emergency fund in weeks; credit score: what counts (source it);
one stock vs many (risk, no names); $20,000 car after five years (source it); long-term care odds (source it); insurance excess vs premium;
the price of waiting a year to save.
