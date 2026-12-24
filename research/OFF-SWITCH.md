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
- **The records are the exception (S31, below):** what only writes down what happened goes on. (Until 2026-12-24 a
  paused addon recorded nothing, and its books went wrong; AH Cold Call and Ench Seller Helper still work that way.)
- Every window of the addon closes when the pause begins, and none opens while it lasts: not by an event (a vendor
  opening), not by a command, not by a button. Resuming brings back the windows that were open.
- Anything the addon was in the middle of stops first (a scan, a shopping order) the way its own Stop does.

What keeps working while paused, so that the switch stays within reach:

- The settings window (the one window that may open), the page under Options > AddOns, and the slash command's
  `pause`, `settings`, `help` and `version` words. Any other command answers one line: "paused. /myaddon pause off
  (or untick Pause in the settings) resumes it." A bare `/myaddon` opens the settings instead of the main window.
- The minimap button stays, and while paused either click opens the settings (its tooltip says so).
- **The minimap button** wears a red X over its icon while paused (S23, Jon 2026-12-18), so the minimap says the
  addon is off without opening anything. No texture file: two bars the addon draws on the button, OVERLAY layer one
  sublevel under the ring, `SetColorTexture(1, 0.1, 0.1, 0.95)`, 24x4, centred, `SetRotation(math.rad(45))` and
  `-45`; both hidden until the pause's refresh shows them, and hidden again on resume. Worked example: Item Sniper
  1.171.0, `ItemSniper/Minimap.lua` (`btn.cross`, shown by `MM.refresh`, which `Pause.set` calls). [sim] in the fake
  client only so far; not yet seen in game. Any texture's `SetRotation` turns it about its centre [doc, general,
  unchecked for Forever].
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

## Records go on while paused, and one addon idle at the auction house (S31)

Jon, 2026-12-24: with Item Sniper and Crafting Buddy both enabled he wants to use one or the other without pausing by
hand, and with the records kept. Built in Item Sniper 1.188.0 and Crafting Buddy 0.71.0, [sim] only.

- **Records:** a handler that only writes down what happened (a purchase already confirmed, mail taken, a post or cancel
  by anyone, a craft, a vendor buy, the bank) runs while paused, quietly: a log line, no chat, no sound. It must not
  send anything: check what the handler calls last (a success handler often asks for the next search), and put a refusal
  at the one place that sends. Mark it with a `pause-exempt: a record` comment, or give the dispatcher a record flag.
- **A request in flight when the pause begins:** one not yet confirmed is dropped (its price answer must not confirm it);
  a confirmed one stays, so its success is recorded. While paused no timer gives up an unanswered one, so look at its age
  before crediting a success to it: the success event does not say whose purchase it was.
- **Idle:** `paused = the player's saved Pause or idle`, so every guard already written serves both. Idle is never
  saved, shows a grey minimap icon instead of the red X, and holds only while the auction house is open.
- **Who is idle** is decided in one file, for both addons (`ItemSniper/AHMode.lua`). Both event frames tell it that the
  auction house opened before running their own handlers, and it acts once, so the order the game calls them in does not
  matter. The addon going idle is switched off before the other is switched on.
- **The switch between two addons is a frame of its own on `UIParent`**, shown whenever the auction house is open, with no
  X, not in `UISpecialFrames`, and outside the list of windows Pause closes. On the addons' windows it went away with
  them, and Jon could not find it again (Item Sniper 1.188.0, seen in game; a bar since 1.190.0 [sim]).
- **Coming back on while the auction house is open:** if it opened while the addon was off, the handlers of
  `AUCTION_HOUSE_SHOW` that were held back are run then.

## Asleep: no window open, no auction house, no chat (S20)

**The owner's rule for every addon** (17 Dec 2026, standard S20): **an addon with no window of its own open sends
nothing to the auction house and says nothing in chat on its own.** It came from Item Sniper's chat spam while he
used another addon at the auction house with Item Sniper's windows closed: its scroll-wheel binding pressed BUY on
every tick, tried to post, and said "the auction house is busy" each time another addon held the throttle; a few of
its readers sent requests with every window closed too. [game, 1.168.0]

What it means, exactly:

- **Open** is shown. A window collapsed to its title bar is open (the owner's decision: what it does goes on, as the
  Minimize all rule S16 says). The settings window and the minimap button do not count: they hold the switches and do
  no work.
- Asleep, the addon sends no auction house request of any kind (no scan, no look, no list of your auctions, no auto
  post round, no settling of cancels), binds no key or wheel of its own that would act at the auction house, and a
  bound key that is still pressed does nothing, quietly.
- Asleep, it prints nothing on its own. It still answers the player's own act: a slash command, an option ticked, and
  what taking mail shows (a sale recorded, items back). A line is fine at the moment the last window closes if the
  addon had to stop something ("every window closed: scanning stopped").
- The first window opened while at the auction house starts whatever the addon starts when the auction house
  opens (an auto start, a first reading, the wheel binding): the player opening a window there is the same as the
  house opening with the window already up. The last window closing stops what runs.
- Pause (S13) is stronger and separate: paused is asleep too, and no window opens.
- Escape (S21) is the usual way to get there: every window of the addon is in `UISpecialFrames`, so one press closes
  them all and the addon sleeps. The owner leaves the auction house with Escape, so a scan ends that way too.

How to build it (Item Sniper 1.169.0 is the worked example, `Pause.lua` "Awake" and `tests/awake_tests.lua`):

1. One boolean, `MyAddon.awake`, kept true to the windows by a poll a few times a second from an `OnUpdate` the
   addon already runs (no hooks on every frame's OnShow/OnHide: windows made later would be missed), and refreshed at
   once where the next moment matters (the auction house opening, Start from a command). Checking twenty frames'
   `IsShown` four times a second costs nothing measurable (Item Sniper's bench, 1.169.0 against 1.168.0).
2. On a change: awake → run the auction-house-open work if the house is open; asleep → stop the scan, clear the
   wheel / key override bindings, drop a request not yet sent.
3. The readers that ran with every window closed ask `MyAddon.awake` first: one line each. Most readers already need
   their window (an addon with one central dispatcher and timer list, Crafting Buddy's `CB.On` / `CB.Every`, can gate
   there once and be done).
4. Chat: a `Print` that returns while asleep unless the line is inside an "ask" (a counter raised around the slash
   handler, the option setters and the mail hooks), and a `Say` for the few lines that always speak (login).
5. The test: 30 s at the auction house with every window closed sends nothing and says nothing; a BUY key or wheel
   press does nothing; a window opening starts the auto start; the one window that does the work (the selling
   window) alone reads what it needs; the last window closing stops the scan.

[sim]: Item Sniper 1.169.0's test suite; not yet seen in game.

A second worked example, smaller: Crafting Buddy 0.49.0 (`UI.lua` `CB.Awake`, `Gate.lua`, `tests/asleep_tests.lua`).
It asks the windows live (no cached flag) wherever it matters, so the auction house opening with a window up works
at once; refuses every request at the one gate (`G.Busy`/`G.Send`); keeps chat quiet unless the line comes in the
same frame as the player's own act (`GetTime()` is one value within a frame, so marking the slash handler, the
option setter, the key handlers and the mail, money, crafting and vendor events with that time needs no counter
to undo on an error) [sim].

## Open questions

- Whether `EnumerateFrames()` is present on Forever (it is in Blizzard's UI code [source]; Item Sniper only uses
  it when it is, and has its list of names besides) [unverified].
- Whether an override binding set while the auction house was open (the scroll wheel as a key) should be cleared
  on pause: Item Sniper leaves it and lets the guarded function do nothing [sim].
