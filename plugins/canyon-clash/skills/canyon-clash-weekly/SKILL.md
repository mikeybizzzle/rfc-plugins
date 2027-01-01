---
name: canyon-clash-weekly
description: Turns Last Z Canyon Clash squad screenshots (Team 1, Team 2 or both) into each team's strategy mail and images. Also shows the leader guide for filling squads. Use when a leader shares a Squad screenshot, asks for the Canyon Clash mail or images, or asks how to set up Canyon Clash squads or formations, what a slot does, or where a sub goes.
---

# Canyon Clash weekly mail and images

## First: is there a request?

**The skill was loaded with nothing else** (no question, no screenshot, no task in the message, or only something like "hi" or "what can you do?"): reply with this menu and stop. Do not run anything, and do not send an image yet.

> **Canyon Clash: what do you need?**
>
> 1. Help setting up formations
> 2. Team 1 and Team 2 plans
>
> New here? Read the leader guide: https://rfc-hero-creator.vercel.app/canyon-clash

If a tool for tappable choices is available, ask with it instead, using the same two options. Put the guide in the question itself: "Canyon Clash: what do you need? Leader guide: https://rfc-hero-creator.vercel.app/canyon-clash". Links there may not open when tapped, so also put the guide line at the end of your next reply, once. Add no other options or explanation.

- If they pick 1: go straight to the setup guide in the next section.
- If they pick 2: reply with only this (plus the guide line if the choices were tappable), leaving out anything already in the chat. Then follow the numbered steps once it arrives.

> Send me:
>
> - Screenshot of the squads
> - Team (1, 2 or both)
> - Date
> - Time

**The message has a request or a screenshot:** skip the menu and do it right away. A squad screenshot with no words means choice 2. If the date or time is missing, make the plans anyway and ask for it at the end.

## If the message is a question about setting up squads

Examples: "how do I set up formations?", "how do I fill the squads?", "what does B3 do?", "where does a sub go?" Our leaders use "formation", "squad" and "lineup" for the same thing here.

- For how to set up or fill the squads: send `assets/canyon-clash-squad-setup.png` as it is, shown in the chat. Do not rebuild it. Add the steps in a few short lines: pick 20 starters and 20 subs, rank starters by total power, fill A1, B1, C1, D1, then A2, B2, C2, D2 and on to D5, then share a screenshot of the squads here to get the mail and images.
- For a guide or announcement for players (find your slot, what each role does): send `assets/canyon-clash-player-guide.png` as it is.
- For one slot or a sub: answer from "Slot roles" and "Rules" below in a sentence or two. Offer the image.
- No screenshot is needed for these, so do not ask for one first. Skip the steps below.
- If the message is clearly about hero or troop formations instead, this guide does not cover that. Say so.

## If a squad screenshot is shared, or the mail or images are wanted

Input: screenshots of the in-game Squad screen for Team 1, Team 2 or both.
Output for each team: the strategy mail, ready to paste, and a "who goes where" image. Plus one "how we win" image that both teams share.

## 1. Read the screenshots

- The dropdown at the top left shows the team (Team 1 or Team 2).
- Each squad is a row of five. Left to right is slot 1 to 5, so the third player in Squad B is B3. A red flag only marks the squad leader.
- The screen scrolls, so one team can take two screenshots. Squad A is often partly hidden at the top: its names still count if they are readable, even when its heading is not. Check that the other rows are headed B, C and D before calling the top row A.
- The game cuts long names with "···". Complete each one in this order, and stop at the first that works:
  1. `references/names.md`, or a player list in the same chat. Ignore symbols at the start of a name when matching. If exactly one current player starts with the visible part, use that name with no flag. If two do, ask which one.
  2. A name written on the avatar that starts with the same letters as the visible part (visible "SFighte···", avatar says "SFIGHTER90"). Use it and flag it as unconfirmed.
  3. Otherwise use the visible part without the dots, going back to the last full word if there is one ("PAIN H···" becomes "PAIN", "Richar···" stays "Richar"). Flag it.
  Never guess a name from the picture itself.
- Capital I and small l look the same in the game's font. Check `references/names.md` for these.
- Copy names exactly, including capitals, accents and symbols.
- A slot with a green plus is open. Leave it empty and it will print as OPEN.

If a whole squad is missing or unreadable, ask for another screenshot of it. Make the other team in the meantime.

## 2. Get the match time

Use the day and time the leader gives, written like `Fri, Jan 1, 18:00 Apocalypse Time`. The two teams can play at different times. If there is none, leave `time` empty and say so. Never reuse a time from an earlier week.

## 3. Generate

Write `teams.json`, with one entry for each team that was shared:

```json
{"teams": [
  {"team": 1, "time": "Fri, Jan 1, 18:00 Apocalypse Time",
   "players": {"A1": "Name", "A2": "Name", "...": "...", "D5": "Name"}}
]}
```

Run it from this skill's folder:

```
python3 scripts/make.py /path/to/teams.json /path/to/output
```

Use Python 3 with Playwright and Chromium. The script can also use a working Chrome or Chromium on PATH. If needed, create a virtual environment outside the plugin folder, then use its Python for `python -m pip install playwright`, `python -m playwright install chromium` and the script. Keep inputs and outputs outside the plugin cache so updates preserve them.

It writes `team-N-mail.txt`, `canyon-clash-team-N-assignments.png` and `canyon-clash-how-we-win.png`, and prints a warning for open slots, a player listed twice, or a missing time.

The leader guide and the player guide are separate and already made: `assets/canyon-clash-squad-setup.png` and `assets/canyon-clash-player-guide.png`. Rebuild them only when the slot roles or the design change, with `python3 scripts/make.py --setup /path/to/output`, and replace the copies in `assets/`.

## 4. Check

- Compare every name and slot in the mail with the screenshot.
- Open each image and look for cut-off or tiny names.
- A player in both teams, or twice in one, is usually a misread. Look again before reporting it.

## 5. Deliver

- Send the images as files: one for each team, then "how we win".
- Put each team's mail in its own code block, copied exactly from the .txt file, under a "Team 1" or "Team 2" heading.
- After that, list only what needs a decision: names that could not be completed, open slots, duplicates, or a missing time. If there is nothing, say it is ready to send.

## Rules

- The role belongs to the slot, not the player. Never move players between slots.
- Do not assign subs. A sub takes the slot and role of the player they replace.
- Keep the mail's wording, order, dashes and emoji. If the leader asks for a change for one week, edit that week's output only. If it is permanent, it has to go in the shared plugin so that every leader gets it. That lives in the GitHub repo `mikeybizzzle/rfc-plugins`. If this chat can change that repo, follow its `CLAUDE.md`. Otherwise, write out the exact change for mbizzzle to make.

## Slot roles

| Slots | Location | Role |
| --- | --- | --- |
| A1, A2 | Left Military Base | Defend, then core |
| B1, B2 | Bottom Military Base | Defend, then core |
| C1, C2 | Enemy Hive | Defend, then core |
| D1, D2 | Our Hive | Defend, then core |
| A3 | Enemy Hive, then Left Military Base when bases open | Hold the base during core |
| B3 | Our Hive, then Bottom Military Base when bases open | Hold the base during core |
| C3, D3 | Boss Area | Attack/Rotate, then core |
| A4, A5 | Enemy Hive | Static |
| B4, B5 | Our Hive | Static |
| C4, C5, D4, D5 | Boss Area | Static |

Leaders fill slots by total power, strongest first: A1, B1, C1, D1, then A2, B2, C2, D2, and on to D5. Squad power totals normally fall from A to D. This is for reference only: do not reorder anyone.
