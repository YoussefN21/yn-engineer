---
name: linkedin-setup
description: One-time check on Youssef's desktop that the LinkedIn system works there (queue branch, browser access, logged-in LinkedIn). Use when he says "ظبط لينكدين", "set up LinkedIn", "/linkedin-setup", or the first time any LinkedIn skill runs on a new machine.
---

# LinkedIn setup on the desktop

How the system works (explain briefly in Egyptian Arabic if he asks):
- A cloud scheduled task "LinkedIn post reminder" runs Sun/Tue/Thu ~10:39 Cairo time. It prepares the next post in `linkedin/queue/` on branch `claude/dreamy-galileo-fqsu3m` and sends a push notification with the text.
- He reviews it (in that session or here). On the desktop he says "انشر البوست" → the `linkedin-post` skill publishes it with his browser.
- `linkedin-profile` applies the profile optimization in `linkedin/profile.md`.

Checks, in order — report each as OK / needs action:
1. **Repo**: the folder is the `yn-engineer` repo; `git fetch origin claude/dreamy-galileo-fqsu3m` works and `linkedin/` exists on that branch.
2. **Browser**: Claude in Chrome tools are available (load the chrome-browser skill; ToolSearch `claude-in-chrome`). If not: tell him to install/enable the Claude in Chrome extension and connect it to the desktop app; the built-in browser is the fallback.
3. **LinkedIn login**: open https://www.linkedin.com/feed/ in a new tab. If it shows the login page, ask him to log in himself (never type his password). Confirm his name shows on the feed.
4. **Media**: confirm he knows where post photos come from (repo `assets/` or his PC, e.g. `E:\Business\...`). Ask him to drop new photos for upcoming posts into `linkedin/media/` (create it if missing) or tell you the path.
5. Optional: if he'd rather have the reminder run on the desktop instead of the cloud, create a desktop scheduled task (Sun/Tue/Thu 10:39 Africa/Cairo) whose prompt is: "Run the linkedin-post skill: prepare the next post, show it to me, and publish only after I approve." Then offer to disable the cloud one.

Then offer the next step: "تحب نظبط البروفايل دلوقتي (/linkedin-profile) ولا ننشر أول بوست (/linkedin-post)؟"
