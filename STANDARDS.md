# Standards and guidelines, in order

The running list of what the owner has decided every addon should do, one numbered entry per decision, newest
last. **Each addon repository keeps a marker of how far it has read this list** (its `CLAUDE.md`, "Notes read up
to: S<n>"). A chat starting on an addon compares the marker with the newest number here, lists the entries the
addon has not seen to the owner, and asks which to adopt **before changing anything**; then moves the marker.
Adopting is the owner's call every time: an entry here is a standard, not an order to every addon at once.

Whoever adds a rule, a standard or a guideline to this repository adds its entry here in the same commit
(`CLAUDE.md`). An entry says: the date, the rule in one line, where to read it, and which addons had it when the
entry was written. A change to a rule gets a new entry that names the one it replaces. The commit list
(`git log --oneline`) is the finer record of what changed when.

| # | Date | The rule, in one line | Read | Had it then |
|---|---|---|---|---|
| S1 | 2026-12-11 | The game is World of Warcraft: Forever, not Classic: no Classic sources, ever. | `README.md`, top | all |
| S2 | 2026-12-11 | Never the whisper sound (`SOUNDKIT.TELL_MESSAGE`); the tests fail on it. | `templates/CLAUDE-TEMPLATE.md` | Item Sniper |
| S3 | 2026-12-11 | Every change to an addon raises its version and gets a plain-words changelog entry with a Build zip link. | `WOW-ADDON-QUICKSTART.md` §17 | Item Sniper |
| S4 | 2026-12-11 | Headless tests against the fake client before every push. | `WOW-ADDON-QUICKSTART.md` §15 | Item Sniper |
| S5 | 2026-12-13 | Options in two places: a cog by the X opening the addon's own settings window, and a page under Options > AddOns. 2026-12-14: both show the same options, order and sections, a "?" help icon by every option, the yellow gear `assets/Gear.tga`. | `research/OPTIONS-MENUS.md` | Item Sniper 1.159.0, Ench Seller Helper, My Little Library |
| S6 | 2026-12-13 | Routine sub-work goes to Haiku or Sonnet subagents; long browser lookups as one in-page script. | `templates/CLAUDE-TEMPLATE.md` | (a way of working) |
| S7 | 2026-12-14 | The version is shown in the settings window only, at its top, read from the `.toc`. (Replaces the 2026-12-14 rule of showing it on the main window.) | `research/OPTIONS-MENUS.md` §1 | Item Sniper, Crafting Buddy |
| S8 | 2026-12-14 | GitHub is the source of truth: push to `main`, then deploy a copy to `G:\My Drive\Wow Add Ons\<Addon>`; never edit the live folder and back-port. | `templates/CLAUDE-TEMPLATE.md` | Item Sniper, Crafting Buddy |
| S9 | 2026-12-17 | A minimap button with a "Show minimap button" option (on by default) in both options places. | `templates/CLAUDE-TEMPLATE.md` | Item Sniper, Crafting Buddy |
| S10 | 2026-12-17 | Always push the newest version without asking and give the `main.zip` link; release zips stay out of the Drive folder. | `templates/CLAUDE-TEMPLATE.md` | Item Sniper, Crafting Buddy |
| S11 | 2026-12-17 | Every window can always be dragged and minimized to its title bar; place and state saved. | `templates/CLAUDE-TEMPLATE.md`, `WOW-ADDON-QUICKSTART.md` §11 | Item Sniper, Crafting Buddy |
| S12 | 2026-12-17 | The window opened or clicked last is in front, and windows are opaque (no rows showing through). | `WOW-ADDON-QUICKSTART.md` §11 | Crafting Buddy 0.11.1 |
| S13 | 2026-12-17 | A Pause switch, first in the settings and `/addon pause`: the whole addon off, no window opens, without the AddOns list and without a /reload; the settings stay within reach. | `research/OFF-SWITCH.md`, `templates/Pause.lua` | Item Sniper 1.166.0, Crafting Buddy 0.16.0, AH Cold Call 0.4.0 |
| S14 | 2026-12-17 | An addon with several windows has Save layout / Load layout by name, and a Default layout per context (the auction house for an auction house addon) that opens and places its windows by itself when that place opens. | `research/WINDOW-LAYOUTS.md` | Save/Load: Item Sniper 1.155.0. Default per context: Item Sniper 1.167.0, Crafting Buddy 0.25.0 (17 Dec) |
| S15 | 2026-12-17 | This list, and the marker: every addon's `CLAUDE.md` says how far it has read (`Notes read up to: S<n>`); a chat lists the newer entries to the owner and asks before adopting any; a new rule here gets an entry in the same commit. | this file, `templates/CLAUDE-TEMPLATE.md` | Item Sniper, Crafting Buddy |
| S16 | 2026-12-17 | The main window has a Minimize all button beside its own minimize button: one click collapses every open window to its title bar (all stay open and keep working); when everything open is collapsed it shows + and expands them all. Also `/<cmd> windows minimize \| expand`. | `WOW-ADDON-QUICKSTART.md` §11, `templates/CLAUDE-TEMPLATE.md` | Item Sniper 1.168.0 |
| S17 | 2026-12-17 | No window runs off the screen: a window is at most about 85% of the screen's height, and a list that grows (the settings first of all, the Options > AddOns page too) scrolls. | `WOW-ADDON-QUICKSTART.md` §11 | Crafting Buddy 0.33.1 |
| S18 | 2026-12-17 | A saved window layout remembers, per window, minimized or expanded; loading it folds or expands each window to match, and the layout list shows it. | `research/WINDOW-LAYOUTS.md` | Crafting Buddy 0.35.0 |
| S19 | 2026-12-17 | Ask before working on an addon that is not the project's main addon: the request may be in the wrong project. No code read, repository attached or change made until the owner says yes. | `templates/CLAUDE-TEMPLATE.md` | (a way of working) |
| S20 | 2026-12-17 | An addon with no window of its own open (collapsed counts as open; the settings window does not count) sends nothing to the auction house and says nothing in chat on its own: no scan, no reading, no bound key or wheel; it still answers a slash command, an option changed and mail taken. The first window opened at the auction house starts what the house opening would have. | `research/OFF-SWITCH.md`, "Asleep" | Item Sniper 1.169.0, Crafting Buddy 0.49.0 |
| S21 | 2026-12-18 | Escape closes the addon: every window of the addon that is shown, the main one too, is in `UISpecialFrames`, so one press of Escape closes them all (and, by S20, puts the addon to sleep). A window that holds a secure button gets a stand-in frame there, so Escape closes it out of combat. | `WOW-ADDON-QUICKSTART.md` §11, "Escape" | Item Sniper 1.170.0, Crafting Buddy 0.49.0 |
| S22 | 2026-12-18 | Before pushing a change that would break or alter a feature the addon already has (what it does, how it is opened, what a setting means, what a key does), show the owner what changes and wait for his word; a change that only adds is pushed at once (S10). Say in the changelog what was altered. | `templates/CLAUDE-TEMPLATE.md` | (a way of working) |
| S23 | 2026-12-18 | The minimap button shows the addon is paused: a red X over its icon while Pause (S13) is on, gone when it is unticked. Drawn by the addon (two red bars, `SetColorTexture` turned 45 degrees), no texture file; the button's clicks and tooltip keep working as S13 says. | `research/OFF-SWITCH.md`, "The minimap button" | Item Sniper 1.171.0 |
| S24 | 2026-12-18 | Commit locally, push rarely: work and commit on the chat's `claude/...` branch, run the tests, and push to GitHub (branch, then fast-forward `main`) only at the end of the session or when the owner asks for a push, to save the free GitHub Actions minutes. The owner's word "push" is the request. Replaces the push timing of S10 (push every change at once); S10's `main.zip` link and S22 still hold. | `templates/CLAUDE-TEMPLATE.md`, "Keep `main` in sync"; this repo's `CLAUDE.md` | (a way of working) |
