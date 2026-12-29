# Same Page, New Design

One landing page for my app [Bill Book](https://bill-book-jade.vercel.app), built twice with the same words. The first version was made without any design skill. The second was redesigned with the [Impeccable](https://github.com/pbakaus/impeccable) design skill.

**Compare them live:** https://same-page-new-design.vercel.app (side by side, laptop or phone size)

![First screen, before and after](screenshots/first-screen-before-after.png)

| On a phone: before | after |
|---|---|
| ![](screenshots/before-phone.png) | ![](screenshots/after-phone.png) |

## How it was made

1. **Step 1, without a skill.** I gave a fresh Claude Code session only the product facts ([prompt](process/step1-prompt.txt)), with no design instructions. Its log shows one action: writing `before.html` ([tool log](process/tool-log.md)).
2. **Step 2, add a design skill.**
   - I installed Impeccable v4.9.0 (commit `c4cd192`, Apache 2.0) into `.claude/skills/impeccable`: its `SKILL.md` and reference guides. That is the same skill skills.sh lists.
   - I left out its helper programs, because they download and run a binary. Impeccable has a documented mode for that: it reads the project's `PRODUCT.md` directly, which is what happened.
   - The skills.sh installer (`npx skills add`) wasn't allowed to run in my workspace, so I copied the files from the skill's GitHub repo instead.
3. **Step 3, redesign.**
   - A second fresh session ran `/impeccable Redesign before.html and save the result as after.html`. The rule was that every word stays the same ([prompt](process/step3-prompt.txt)).
   - Its log shows it read Impeccable's `new-work`, `mode-persuade` and `craft-floor` guides, wrote the page, then checked it at 390 px and 1280 px and fixed what it saw ([reply](process/step3-reply.txt)).

## Done when

| Check | Result |
|---|---|
| You have both before.html and after.html | ✅ [before.html](before.html), [after.html](after.html) |
| The words in both files match | ✅ `python3 check_words.py before.html after.html` compares every word in order (562), the alt text and labels, and all 8 link targets. **Identical.** It reads the HTML itself, so text hidden in the FAQ or turned to capitals by CSS still counts. |
| The redesign works on a phone | ✅ No sideways scrolling at 360, 390 or 1280 px. The main button runs full width on a phone, tap targets are large, and the bill fits the screen. See the [phone screenshot](screenshots/after-phone.png) or use **Phone** on the live compare page. |
| You can name 3 design changes and why each one helps | ✅ Below. |

## Three design changes and why each one helps

**1. A look taken from the shopkeeper's own world instead of the default "AI startup" look.**
- *Before* was cream and green with rounded white cards, the template nearly every AI-made page gets.
- *After* is built from the paper bill book every kirana counter already has:
  - the deep red cloth cover of a bahi-khata, with a gold border, for the top and bottom;
  - the pink duplicate page with ruled lines and a red margin for the middle;
  - carbon-paper blue for "How it works".
- *Why it helps:* the people this page is for recognise it at once as being about billing, so it feels familiar and trustworthy rather than like another app ad. It also stops looking like every other generated page.

**2. Type with a job to do, and a clearer order of importance.**
- *Before* used one plain sans-serif in bold and regular.
- *After* has three fonts, each with a job:
  - **Rozha One**, a high-contrast display face from an Indian type foundry, for headlines in gold on red;
  - a clean sans for reading;
  - **Kalam**, a handwriting face, for the items and amounts on the sample bill, written as if in carbon-blue pen.
- *Why it helps:* the headline, the explanation and the example are now three clearly different things, so the eye knows where to go first. The handwritten bill shows what using the app feels like better than a sentence could. It even writes itself in line by line when the page loads (switched off for people who turn off animations).

**3. Layout that reads like a ledger and puts the button where a thumb is.**
- *Before* used card grids everywhere and a small button on a phone.
- *After*:
  - the three facts and six features sit in ledger rows and columns with thin rules, not floating cards;
  - the three steps are tear-off stubs joined by perforations;
  - on a laptop the FAQ heading gets its own column;
  - on a phone the main "Open Bill Book →" button runs full width, high in the first screen.
- *Why it helps:* rows scan faster than a wall of identical boxes, and they suit lists of short facts. A full-width button near the top makes the one thing the page wants (open the app) the easiest thing to do on a phone, where most shop owners will see it.

## Files

```
before.html / after.html   the two pages
index.html                 side-by-side compare page (the Vercel site)
check_words.py             proves the words match
.claude/skills/impeccable  the design skill as installed (SKILL.md, reference guides, licence)
process/                   both prompts, both replies, the product facts and each session's tool log
screenshots/               laptop and phone, before and after
```

## Licence

Copyright © 2026 Aditya Tomar. All rights reserved.

This repository is public so the work can be viewed as part of my portfolio. It is not open source: please don't copy, reuse or resubmit it without my permission. Details are in [LICENSE](LICENSE). The impeccable design skill under .claude/skills is its authors' work and keeps its own Apache 2.0 licence.
