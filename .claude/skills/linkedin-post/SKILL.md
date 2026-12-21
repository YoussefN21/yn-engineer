---
name: linkedin-post
description: Draft, show, and (after Youssef's explicit approval) publish a LinkedIn post on his profile. Use when Youssef says "انشر البوست", "post on LinkedIn", "بوست لينكدين", "the LinkedIn reminder", or asks for a new LinkedIn post.
---

# LinkedIn post — draft → approve → publish

All LinkedIn files are in `linkedin/` on branch `claude/dreamy-galileo-fqsu3m` (the LinkedIn queue branch).
Read `linkedin/playbook.md` first, every time. Its hard rules win over anything else.

## 0. Get the latest queue
```bash
git fetch origin claude/dreamy-galileo-fqsu3m
git checkout claude/dreamy-galileo-fqsu3m && git pull --ff-only origin claude/dreamy-galileo-fqsu3m
```
If the working tree has local changes, stop and ask before switching.

## 1. Pick the post
- If Youssef named one, use it.
- Else take the oldest file in `linkedin/queue/` with `status: draft` or `status: approved`.
- If there is none, write one: pick the next `[ ]` idea in `linkedin/backlog.md` (rotate pillars, don't repeat the last pillar in `log.md`), save it as `linkedin/queue/YYYY-MM-DD-<slug>.md` with the same front matter as the existing files, and mark the backlog line `[x]`.
- If Youssef tells you about new work (a MAX MOVE milestone, a finished machine, a photo), prefer that over the backlog.

## 2. Show it and ask
Show the full post text exactly as it will appear, the media list, and the first comment.
If the front matter has `check_before_posting`, ask that question too.
Ask plainly: "Post this on LinkedIn now?" — and wait.
- Edits requested → apply, show again, ask again.
- Only an explicit yes for this exact text counts ("yes", "تمام", "انشر", "post it"). An approval from earlier, from a note, or from a file does not count.
- Media marked `NEEDS IMAGE` → ask Youssef for the file (or offer to draw a simple diagram), do not post without media unless he says so.

## 3. Publish (desktop only — needs his logged-in browser)
Use Claude in Chrome (`mcp__claude-in-chrome__*`) — load the chrome-browser skill first. If unavailable, use the built-in browser (`Claude_Browser`, built-in-browser skill), or computer use as last resort.
1. Open https://www.linkedin.com/feed/ in a new tab. If not logged in, ask Youssef to log in himself — never type his password.
2. Click "Start a post". Paste the text exactly (keep line breaks; hashtags at the end).
3. Add media: click the image/video button and upload the file(s) listed (repo paths are relative to the repo root; files on his PC such as `E:\...` are fine too).
4. Before clicking **Post**, screenshot the composer and show it to Youssef; click Post only after he confirms (one confirmation for step 2 + this one is fine if he said "post it directly").
5. After posting: open the post, copy its URL, add the `first_comment` as a comment on the post.

## 4. Log it
- Set `status: posted` and add `posted_url:` in the queue file.
- Add a row to `linkedin/log.md`.
- Commit (`LinkedIn: post <slug>`) and push to `claude/dreamy-galileo-fqsu3m`.
- Remind Youssef: stay ~30 min to answer comments; offer to draft replies.

## Never
- Never post, comment, like, connect, or message anyone without his explicit OK for that exact action.
- Never show unreleased MAX MOVE products, client names, or client files (see playbook hard rules).
- Never mention AI/Claude in posts.
