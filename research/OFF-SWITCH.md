# The off switch: pause the whole addon without the AddOns list and without a /reload

**The owner's standard for every addon** (17 Dec 2026; standard S13 in `STANDARDS.md`). Every addon has a
**Pause** box, the first option in its settings (so in both places: the cog's settings window and the page under
Options > AddOns, `research/OPTIONS-MENUS.md`), and a slash word for it (`/myaddon pause [on|off]`). Ticked, the
addon does nothing and no window of it opens, until it is unticked. Nothing is disabled in the game's AddOns list
and no /reload happens either way: it is for switching an addon off for a short while, and back on.

What "does nothing" means, exactly:

- No game event reaches a handler, except the ones a paused addon must still take (below).
- No `OnUpdate` ticks, no timer fires (they wait; what was due runs once the addon resumes).
- No key binding and no mouse wheel press does anything.
- No `hooksecurefunc` body records anything (a sale taken from the mailbox while paused is not counted: the
  changelog tells the owner to take mail after resuming).
- Every window of the addon closes when the pause begins, and none opens while it lasts: not by an event (a vendor
  opening), not by a command, not by a button. Resuming brings back the windows that were open.
- Anything the addon was in the middle of stops first (a scan, a shopping order) the way its own Stop does.

What keeps working while paused, so that the switch stays within reach:

- The settings window (the one window that may open), the page under Options > AddOns, and the slash command's
  `pause`, `settings`, `help` and `version` words. Any other command answers one line: "paused. /myaddon pause off
  (or untick Pause in the settings) resumes it." A bare `/myaddon` opens the settings instead of the main window.
- The minimap button stays, and while paused either click opens the settings (its tooltip says so).
- The saved value: `paused` is a setting, so a paused addon stays paused over a /reload, and says so in chat at
  login (`PLAYER_ENTERING_WORLD`).

Events a paused addon still takes (`PAUSE_OK`): `ADDON_LOADED`, `PLAYER_LOGIN`, `PLAYER_ENTERING_WORLD`,
`PLAYER_LOGOUT` (saving), and every "closed" event: `AUCTION_HOUSE_CLOSED`, `MERCHANT_CLOSED`, `MAIL_CLOSED`,
`BANKFRAME_CLOSED`, `TRADE_SKILL_CLOSE`. The closes get through so that nothing in the addon believes the auction
house, a vendor or the mailbox is still open when it resumes. The opens do not. [sim] (Item Sniper 1.166.0 and
Crafting Buddy 0.16.0, their test suites; not yet seen in game.)

## How to build it

One boolean, read first by everything that reacts to the game. `templates/Pause.lua` in this repository is the
drop-in file (replace `MyAddon` / `MyAddonDB`); what it does not do is the sweep through the addon's own files.

1. **The flag.** `MyAddon.paused`, the saved `MyAddonDB.paused` cached as a plain boolean, set at `ADDON_LOADED`
   and by `MyAddon.SetPaused(on)`. One table read per event: Item Sniper's bench shows no cost
   (`docs/SPEED.md`, 1.166.0 against 1.165.0).
2. **The guard, in the first line of every handler:**
   - an `OnEvent` handler that sees the event: `if MyAddon.paused and not MyAddon.PAUSE_OK[event] then return end`
   - one that does not (a frame registered for one event), an `OnUpdate`, a `hooksecurefunc` body, a binding's
     global function (`MyAddon_BuyPressed`): `if MyAddon.paused then return end`
   - a handler that must keep running (the loader, the minimap button's drag, a chat tab's readiness, the pause
     frame itself) carries a `-- (pause-exempt: why)` comment instead.
   An addon with one central event frame and one timer list (Crafting Buddy's `CB.On` / `CB.After` / `CB.Every`)
   puts the guard in those three places and only its stray frames, hooks and bindings need their own.
3. **The windows.** `SetPaused(true)` hides every top-level window but the settings and remembers which were
   shown; `SetPaused(false)` shows them again. An addon whose windows come from one builder (Crafting Buddy's
   `UI.Window`) also makes the builder's `OnShow` hide the window again while paused, unless it is the settings
   window (`win.pauseExempt`): then nothing can open a window by mistake. Item Sniper, whose windows are many and
   separate, lists them (the Windows menu's pages, the main window, the pop-ups by name, and in game every frame
   named `ItemSniper...` straight under `UIParent` from `EnumerateFrames()`).
4. **The reach.** The main window's `Show` opens the settings instead while paused; the minimap button's left
   click does the same; the slash command refuses every word but `pause`, `settings`, `help`, `version`, and a
   bare command opens the settings.
5. **The option.** First section "Pause", one box "Pause <Addon>", help text saying what it does and how to
   reach the settings while it is on. Declared where the addon declares its other options, so it lands in both
   places by itself.
6. **The test that keeps it true.** A test reads every file the `.toc` lists and fails when a
   `SetScript("OnEvent"`, `SetScript("OnUpdate"`, `hooksecurefunc(` or `function MyAddon_...Pressed` line has
   neither `MyAddon.paused` within its next three lines nor a `pause-exempt` comment. Item Sniper's
   `tests/pause_tests.lua` and Crafting Buddy's are the worked examples; a second test pauses the addon in the
   fake client and checks that an event, a timer, a key press and a window open do nothing, that a "closed" event
   gets through, and that resuming brings the windows back.

Worked examples: Item Sniper 1.166.0 (`ItemSniper/Pause.lua`, 46 files swept), Crafting Buddy 0.16.0
(`CraftingBuddy/Core.lua`, "Pause") and AH Cold Call 0.4.0 (`AHColdCall/Pause.lua`; an addon with one central
dispatcher, `CC.On`, so the guard sits there and only its button, a deep-scan `OnUpdate`, a `hooksecurefunc` and the
panel needed their own). All [sim]: the owner has not yet tried them in game.

## Open questions

- Whether `EnumerateFrames()` is present on Forever (it is in Blizzard's UI code [source]; Item Sniper only uses
  it when it is, and has its list of names besides) [unverified].
- Whether an override binding set while the auction house was open (the scroll wheel as a key) should be cleared
  on pause: Item Sniper leaves it and lets the guarded function do nothing [sim].
