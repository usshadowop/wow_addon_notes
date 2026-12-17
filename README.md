# WoW addon notes (World of Warcraft: Forever)

The shared knowledge base for every WoW addon project of this owner. One repository holds what has been learned
about the client, its API and how to work on an addon with Claude chats, so that a new addon starts with all the
work done before, and every project's new findings come back here for the next one.

**The game is World of Warcraft: Forever, not WoW Classic.** Its items are vanilla-era, but its client and API are
Forever's (interface 16001, the modern `C_AuctionHouse`). Nothing in this repository comes from Classic
documentation, Classic forums, Classic addon guides or TradeSkillMaster's Classic data, and nothing from them goes in.

## What is here

| File | Read it when |
|---|---|
| [`WOW-ADDON-QUICKSTART.md`](WOW-ADDON-QUICKSTART.md) | **The core file.** Before any addon work: the client, the addon skeleton, restricted calls, key bindings, the auction house, bank, mailbox, items, chat, UI, Lua 5.1 traps, the fake client for tests, and the way of working. |
| [`research/AUCTION-HOUSE-SPEED.md`](research/AUCTION-HOUSE-SPEED.md) | Before building anything that searches or buys at the auction house: the throttle, the request budget, the one real speed lever, and the open questions. |
| [`research/PROFESSIONS.md`](research/PROFESSIONS.md) | Before touching a profession window: reading recipes (`C_TradeSkillUI`), skill-up difficulty and icons, craftable counts, and the character's profession list without a window. |
| [`research/ITEM-TEXT-AND-MAP-PINS.md`](research/ITEM-TEXT-AND-MAP-PINS.md) | Before reading books, plaques or letters (`ITEM_TEXT_*`), or putting pins on the world map (MapCanvas data providers, `C_Map`). |
| [`research/GAME-DATA-SOURCES.md`](research/GAME-DATA-SOURCES.md) | Before pulling item, object or book data from the web: wago.tools' copy of the client tables (DB2), Wowhead's Forever pages, and how each treats scripts. |
| [`research/OPTIONS-MENUS.md`](research/OPTIONS-MENUS.md) | Before building any addon's window or settings: the owner's standard of a cog by the X that opens the addon's own settings window, plus a page under Options > AddOns with the same settings, and how to build both with Forever's `Settings` API. |
| [`research/ROTATED-TEXT.md`](research/ROTATED-TEXT.md) | Before turning text on its side (a book spine, a vertical label): why a wrapped rotated `FontString` cannot be centred, and the line-by-line way that can. |
| [`research/TARGET-AND-PING.md`](research/TARGET-AND-PING.md) | Before helping the user find another player: targeting from a secure button, raid markers, `/ping`, surnames, and how to tell whether a ping went out. |
| [`assets/`](assets) | Shared art for every addon: `Gear.tga`, the owner's yellow gear for the options cog (copy it into each addon as `media\Gear.tga`), its preview `Gear.png`, and `make_gear.py`, which draws it. |
| [`templates/CLAUDE-TEMPLATE.md`](templates/CLAUDE-TEMPLATE.md) | When starting a new addon repository: copy it to the new repository's `CLAUDE.md` and fill in the blanks. |
| [`CLAUDE.md`](CLAUDE.md) | Rules for chats that change this repository. |

Add a file under `research/` for each large subject (the mailbox, a profession window, a UI library) rather than
growing the quick start past what one chat can read in a sitting.

## How to use it in an addon project

1. **Attach this repository to the project** alongside the addon's own repository, so every chat can read it.
   For a Claude project: Project settings > Resources > add `usshadowop/wow_addon_notes`.
2. **Point the addon's `CLAUDE.md` at it.** The template does this: the first step of any addon work is to read
   `WOW-ADDON-QUICKSTART.md` here, and the research file for the area being touched.
   It also carries the owner's standing rules for every chat (Forever not Classic, no whisper sound, options in
   two places that match exactly, with a "?" help icon by every option, a minimap button the player can show or hide, every window draggable and minimizable, the version in the settings window only, GitHub as the source of truth with deploys copied to the PC, every change pushed at once with the `main.zip` link given, release zips kept out of the Drive folder, routine work handed to Haiku or Sonnet subagents to save tokens).
3. **Commit new general findings back here**, in the same chat that learned them, with a confidence tag. If a
   finding corrects something written here, change the text rather than add a second version of it, and name the
   client build it was seen on.
4. **Keep the addon's own detail in the addon's repository.** What belongs here is true for any addon on this
   client: an API's real behaviour, a client quirk, a way of working. What a particular addon does with it (its
   commands, its settings, its code map) stays with that addon.

## Confidence tags

Every claim about the game carries one of these tags, and a reader trusts the tag, not the prose:

- **[doc]** from Blizzard's API documentation for this client (`Blizzard_APIDocumentationGenerated` on the
  `forever` branch of `Gethe/wow-ui-source`).
- **[source]** read in Blizzard's UI code for this client (the `forever` branch), not seen in the game.
- **[game]** measured in the game, with traces. Say which build.
- **[sim]** shown only by a fake client (the test stub), not yet checked in the game.
- **[unverified]** believed but not proven on a live server. Name where the belief comes from (another addon's
  code, a guide, a forum post).

A finding moves up the ladder when it is checked: **[sim]** or **[unverified]** becomes **[game]** once a trace
shows it. When the game disagrees with the notes, the game wins: fix the notes, and the fake client.

## Sources that count

In order: what the owner reports from the game (with traces), Blizzard's UI code and API documentation for this
client on the `forever` branch of `Gethe/wow-ui-source`, and Forever addons that work (auxForever, Point Blank
Sniper's Forever `.toc`, TradeSkillMaster's `TSM_API`). Outside material is named as general and unchecked for
Forever when it is the only source.

## Where it came from

Item Sniper, `usshadowop/item_sniper` (private): 140+ releases of an auction house sniping addon, with a headless
test suite, a benchmark and in-game traces. Its code is the worked example for most sections of the quick start
(section 16 there lists which file shows what).
