# Window layouts: Save layout, and a Default layout that opens by itself

**The owner's standard for every addon with more than one window** (17 Dec 2026; standard S14 in `STANDARDS.md`).

1. **Save layout.** The player arranges the addon's windows (which are open, where each stands, minimized or not)
   and saves that under a name. **Load layout** puts every window back where the layout has it, opens the windows
   it had open and closes the ones it had closed. Any number of named layouts; delete one by name.
2. **Default layout.** One saved layout can be marked the default **for a context**: the place where the addon
   does its work. For an auction house addon the context is the auction house: when the auction house window
   opens, the addon opens the windows of its default layout and places them as saved, by itself. Other contexts
   are the mailbox, a vendor, a profession window, or "the addon's main window opens" for an addon with no such
   place. A context with no default layout does nothing new: the windows stay as they were left.
3. **Where it lives.** In the Windows menu (or wherever the addon lists its windows): Save layout, Load layout
   (the saved names, the default marked), a "Default at <context>" choice beside each name, and Delete. Slash words
   for the same: `/myaddon layout save|load|delete <name>`, `/myaddon layout default <name> [context]`. Saved in
   the addon's settings table, so it holds over a /reload and on every character.

Saved shape (Item Sniper 1.155.0, the worked example of 1 and 3; `ItemSniper/Windows.lua`, "Layouts"):

```lua
MyAddonDB.layouts[name] = { pos = { [frameName] = { left, top } }, open = { [frameName] = true } }
-- or, per window (Crafting Buddy 0.25.0+): layouts[name][frameName] = { x, y, open = true, min = true }
MyAddonDB.layout = name            -- the layout last saved or loaded, offered when Save asks for a name
MyAddonDB.defaultLayout = { auctionHouse = name }   -- (2) the default per context
```

**Minimized or expanded is part of a layout** (the owner, 17 Dec 2026; S18). Save stores, for every window, whether
it is folded to its title bar, and Load folds or expands each window to match, including a window that is folded
when the layout loads but was expanded when saved. Fold through the window's own minimize function so the state is
saved like a hand click and the "no blink" guards apply (`WOW-ADDON-QUICKSTART.md` §11). Show it in the layout
list: each row says how many windows it opens and how many of those are minimized, and its tooltip lists each open
window as minimized or expanded. Crafting Buddy 0.35.0 (`CraftingBuddy/Layouts.lua`: `L.Save` keeps
`{ x, y, open, min }` per window, `L.Load` calls `UI.Minimize(win, min)`, `L.States(name)` feeds the row)
[sim, tests only, not yet seen in game].

Saving takes an open window where it stands and a closed one where it is remembered. Loading moves every window
to its place (remembered, as a drag would be), opens the ones that were open and closes the ones that were not, the
main window included: with Escape (S21) and Close all (S29) closing it too, a default layout that only moves it brings
back every window but that one [sim; the owner reported it on Item Sniper 1.191.0, fixed in 1.191.1]. Clamp a place to the screen by
the height the window will have (folded or expanded in the layout), not the one it has before the load. A "lock windows" option, where the addon has one, stops drags
but not a load. [sim] (Item Sniper 1.155.0, its tests; the owner uses Save and Load layout in game [game, 1.155.0+].)

The default layout (2) applies when the context's "show" event comes (`AUCTION_HOUSE_SHOW`, `MAIL_SHOW`,
`MERCHANT_SHOW`, `TRADE_SKILL_SHOW`) and the addon is not paused (`research/OFF-SWITCH.md`): load the layout, then
let the windows that open at that place by themselves open as usual. Applying it a second time while the place
is already open does nothing. Built 17 Dec 2026 [sim, tests only, not yet seen in game]: Item Sniper 1.167.0
(`ItemSniper/Windows.lua`, "Default layouts": places `ah`, `mail`, `vendor`; AH/Mail/Vendor buttons on each row of
Windows > Load layout, `/snipe layout default <name> [place]`) and Crafting Buddy 0.25.0 (`CraftingBuddy/Layouts.lua`:
places `ah`, `prof`; a Layouts window with Save, a row per layout with AH/Prof buttons, `/cb layout ...`). Both
apply the default once per opening and reset on the place's "closed" event. A caution from the Item Sniper build: a
helper named `Win.place` collided with an existing function of that name and broke the Windows menu (fixed in
1.167.1); give layout helpers names of their own.
