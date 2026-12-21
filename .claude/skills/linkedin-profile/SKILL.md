---
name: linkedin-profile
description: Apply the prepared LinkedIn profile optimization (headline, About, experience, featured, skills, banner) to Youssef's LinkedIn profile through his browser. Use when he says "ظبط البروفايل", "optimize my LinkedIn profile", or "/linkedin-profile".
---

# LinkedIn profile — apply `linkedin/profile.md`

Desktop only (needs his logged-in browser). Fetch the queue branch first, as in the linkedin-post skill (`claude/dreamy-galileo-fqsu3m`).

1. Read `linkedin/profile.md`. Ask Youssef which headline (A or B) and whether he wants to change anything. Check facts with him (dates, titles, ISM LTD / Rebuilt still current?).
2. Open https://www.linkedin.com/in/youssefheshamnasr/ with Claude in Chrome (load the chrome-browser skill), or the built-in browser. If not logged in, he logs in himself.
3. **Screenshot the current profile first** and save the current headline/About text to `linkedin/profile-before.md` (so it can be restored).
4. Go section by section, in this order: Headline → About → Experience entries → Featured → Skills (pin top 3) → Licenses & certifications → "Open to: providing services" → banner/photo.
   For each section: fill the field, show him the filled form (screenshot), and click **Save only after he says yes**.
5. LinkedIn may ask "Share profile changes with your network?" — keep it **off** unless he says otherwise (except the MAX MOVE position if he wants an announcement).
6. Banner: if he wants one, generate a 1584×396 PNG (dark background, render from `assets/images/renders/`, the line "Biomechanics-driven gym equipment design", yn-engineer.com), show it, then upload.
7. At the end, list what changed, commit `profile-before.md` + any banner file, push to `claude/dreamy-galileo-fqsu3m`.

Never change name, email, phone, privacy settings, or connections without being asked.
