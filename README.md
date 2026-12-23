# Money in a Minute: video files

This branch holds the video files for the Money in a Minute Facebook page.
Buffer downloads each video from here when a post is scheduled.

## If you are working on Facts Lore, stop here

This branch is not part of Facts Lore.

- Facts Lore files live on the `main` branch. Nothing on this branch is for Facts Lore.
- Do not read, edit, rename, move or delete anything on this branch.
- Do not merge this branch into `main`, and do not merge `main` into this branch.
- Do not delete this branch. Scheduled posts point at the files here, and removing
  a file can break a post that has not gone out yet.

The owner of this repository asked for this separation.

## If you are working on Money in a Minute

- Work only on this branch. Do not touch `main`.
- `videos/` holds one .mp4 per video, named in lower case with hyphens.
- Add new files; do not rename or delete a video that a scheduled post still uses.

- How the channel is run: `kit/PLAYBOOK.md`. Results: `kit/log/`. Video maker: `kit/engine.py`, `kit/episodes.py`, `kit/check.py`.
