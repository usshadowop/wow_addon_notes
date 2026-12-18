# The activity log every addon keeps (S25)

The owner's standard (2026-12-18): **every addon has a log window** that records everything the addon does and
everything that goes into or comes out of it, so that a question ("did it buy that?", "who whispered me while I was
away?", "why did it post at that price?") can be answered in game and again later from the saved file.

## What goes in

One timed line per event, in plain words with the numbers that matter (item, count, price, who). At least:

- **Out of the addon:** every auction house request it sends (search, buy, post, cancel), every mail it fills
  in, every line it writes in chat or whispers it sends, every setting it changes by itself, keys and wheel
  actions it carried out.
- **Into the addon:** money received (mail taken, sales, refunds), items received (mail, loot it watches,
  purchases landing), whispers and other chat lines it reads or reacts to, auction house results and events it
  acted on, the auction house or mailbox opening and closing, a setting the player changed and to what.
- **Its own state:** paused or resumed (S13), asleep or awake (S20), errors and refused calls (a purchase that
  failed, a post the house refused), and anything it decided not to do and why (a held craft, a skipped buy).

Each line has a kind, so the window can filter: a tick box per kind, with chat lines off to start with when they
repeat other entries. Money is formatted as gold/silver/copper, never raw copper.

## The window

- Opened from a **Log** button on the main window and by `/<cmd> log`; it is a window like any other (S11
  draggable and minimizable, S12 in front and opaque, S17 scrolls, S21 Escape closes it, S14 layouts place it).
- Newest at the bottom, scrolled to the newest unless the player has scrolled up; each line shows the time (local
  clock) and the kind.
- Tick boxes per kind, a search or filter box when the log is long, and a **Clear** button that asks first.
- Nothing in the window sends anything anywhere: it only reads.

## Saved

The entries are saved (`SavedVariables`), newest N kept (Crafting Buddy keeps 3000), so that a chat can read
`WTF\Account\<account>\SavedVariables\<Addon>.lua` after a /reload and answer from it. An entry is a small table:
`{ t = time(), k = kind, m = text }` plus whatever the addon needs (character, whether automation did it). Writing
to the log must stay cheap: append to a table, trim when over the cap, never rebuild the window on every entry
while it is hidden; refresh it when shown. The log must never slow the thing it records (Item Sniper's rule:
sniping never gets slower).

## Worked example

Crafting Buddy `CraftingBuddy/Log.lua` (0.27.0 on; kinds with tick boxes since 0.32.0): `Log.KINDS`, `Log.ORDER`,
`Log.LABEL`, `Log.HELP`, the `/cb log` window, `CraftingBuddyDB.log`. [sim] as a design; the window has been used
in game by the owner.

Item Sniper `ItemSniper/Log.lua` (1.174.0): the same shape with sixteen kinds (buy, post, cancel, sale, back, gold,
vendor, de, ah, mail, command, setting, pause, whisper, error, message), newest at the bottom, a Find box, Export
into the addon's text window, Clear with a second click. Two choices worth copying: nothing is logged per auction
house request (the sniper sends several a second; its trace has those), and `Log.add` only marks the window dirty,
which repaints from its own OnUpdate at most five times a second. The gold kind logs every `PLAYER_MONEY` change
with the new total ("+1g 23s 45c (now 1,234g)"), which is the cheapest way to meet "all money received". [sim]:
not yet used in game.
