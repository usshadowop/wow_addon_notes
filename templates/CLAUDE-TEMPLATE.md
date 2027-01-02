# Notes for Claude sessions

<!-- Template from usshadowop/wow_addon_notes/templates/CLAUDE-TEMPLATE.md. Copy it to the new addon repository
     as CLAUDE.md, replace every <...>, and delete the parts that do not apply. Keep the owner's rules. -->

**The rules shared by every addon repository are kept once, in `CLAUDE.md` of `usshadowop/wow_addon_notes`, section
"Rules for every addon repository" (S27):** latest code first, start at `ADDON-MAP.md` and read by need (S26), Forever
is not Classic, never the whisper sound, the Pause switch, ask before altering a feature (S22), commit locally and
push rarely with a Drive copy after each addon commit (S24), versions and changelog, tests. They apply here in full.
If that file is not in the chat, read that section first. This file holds only what is particular to <Addon Name>.

Names for those rules: `<Addon>` is `<AddonFolder>` (`<AddonFolder>/<AddonFolder>.toc`), `<repo>` is `<repo>`, the
slash command is `/<cmd>`, the Drive folder is `G:\My Drive\Wow Add Ons\<AddonFolder>`.

**Notes read up to: S<n> (<date>).** <which standards are built here, which were declined>

A new addon also gets a row in `ADDON-MAP.md` (sections 1, 2 and 4) and, if it uses another addon's names, a row in
section 3 and in `LINKS` of `tools/addon_map.py`.

## Particular to this repository: the interface standards a new addon is built with

- **Options in two places:** a cog button (the yellow gear, `assets/Gear.tga` in `wow_addon_notes`, copied to
  `media\Gear.tga`) next to the X on the main window opens the addon's settings window, and the same settings have a
  page under Options > AddOns. The two match exactly (same options, order and sections) and every option has a "?"
  help icon with a hover tooltip. See `research/OPTIONS-MENUS.md` in `wow_addon_notes`.
- **A minimap button with an option to show or hide it:** a "Show minimap button" checkbox (on by default) in both
  options places; turning it off hides the button at once and is saved.
- **Every window can always be dragged and minimized:** drag by the title bar, a minimize button that collapses
  it to the title bar; position and minimized state saved; never optional.
- **Show and hide columns in every list (S34)**: `templates/Columns.lua`, with its test. `research/COLUMNS.md`.
- **A Minimize all button on the main window**, beside its own minimize button: every open window down to its
  title bar in one click (all stay open); + expands them all once everything open is down. Also
  `/<cmd> windows minimize | expand`. Quick start §11, "Minimize all".
- **A Close all button** left of it (S29): every open window closes, the main one too, as Escape does. Also
  `/<cmd> windows close`. **A button that opens a window closes it on a second click** (S30). Quick start §11.
- **A log window (S25):** a Log button on the main window and `/<cmd> log` open a timed record of everything the
  addon does and everything into or out of it (auction house requests and results, buys, posts, mail and money
  taken, whispers and chat read or written, settings changed, pause/sleep, errors), one kind per line with tick
  boxes to filter, saved in the SavedVariables so a chat can read it from the WTF file. See
  `research/ACTIVITY-LOG.md` in `wow_addon_notes`; Crafting Buddy's `Log.lua` is the worked example.
- **Escape closes the addon:** every window, the main one too, is in `UISpecialFrames`, so one Escape closes them all
  (and the addon sleeps, below). A window holding a secure button gets a stand-in frame there. Quick start §11, "Escape".
- **Asleep with every window closed:** with no window of the addon open (collapsed counts as open; the settings
  window does not), nothing goes to the auction house, no key or wheel of the addon's acts, and nothing is printed
  on its own (slash commands, option changes and mail taken still answer). See `research/OFF-SWITCH.md`, "Asleep".
- **Save layout and a Default layout** when the addon has more than one window: layouts by name, and a default per
  context (the auction house for an auction house addon) that opens and places the windows by itself when that
  place opens. See `research/WINDOW-LAYOUTS.md`.
- **Show the version in the settings window only**, at its top, not on the main window. Read it from the `.toc`
  with `C_AddOns.GetAddOnMetadata` so it always matches the build.
- **Keep release zips out of the Drive folder.** Cloud chats cannot delete files there, so release and CurseForge
  zips live in the Claude project's files (`/mnt/project-files/`). If old zips are in the Drive folder after a
  deploy, ask the owner to delete them by hand.
- **<Rules particular to this addon: what it must never do by itself, its main flows, what its tests enforce.>**
