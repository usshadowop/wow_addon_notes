# WoW addon quick start (World of Warcraft: Forever)

The core file of the shared `wow_addon_notes` repository: read it before starting work on any addon for this
client. It collects what was learned building Item Sniper (140+ releases): the client, the addon skeleton, the
API rules that are not obvious, auction house and mailbox behaviour measured in the game, and a way of working
(tests, versions, releases) that held up. When an addon project learns something general about the client or
its API, it goes here, with the same tags (see `README.md`).

**Ten rules from the owner, for every addon and every chat:**
- **This game is World of Warcraft: Forever, not WoW Classic.** Its items are vanilla-era, but its client and API
  are Forever's (interface 16001, the modern `C_AuctionHouse`). Do not search for, read, cite or reason from Classic
  documentation, Classic forum posts, Classic addon guides or TradeSkillMaster's Classic data. Go by this file, the
  `forever` branch of `Gethe/wow-ui-source`, and what the owner reports from the game. When outside material is the
  only source, say it is general and unchecked for Forever.
- **Never use the whisper sound** (`SOUNDKIT.TELL_MESSAGE`) for anything: it makes the player think a whisper came in.
- **Every addon has options in two places:** a cog button (the owner's yellow gear, `assets/Gear.tga`) next to the X
  on its main window that opens the addon's settings window, and a page under Options > AddOns. The two match
  exactly: the same options, order and sections, with a "?" help icon and hover tooltip by every option.
  `research/OPTIONS-MENUS.md` says how to build both from one piece of code.
- **Every addon has a minimap button, with an option to show or hide it.** A "Show minimap button" checkbox (on by
  default) in the settings, in both places like every other option; turning it off hides the button at once and
  the choice is saved. Build the button as in section 11's "Minimap button" note; the options code in
  `research/OPTIONS-MENUS.md` already carries the checkbox. The owner's call, 17 Dec 2026.
- **Every window can always be dragged and minimized.** Every window an addon opens (main window, settings window,
  any pop-up or list) can be dragged by its title bar and has a minimize button that collapses it to the title bar
  and back. Both the position and the minimized state are saved, and no setting turns either off. Section 11's
  "Draggable, minimizable windows" note says how. The window opened or clicked last comes to the front, with a
  solid background, so nothing behind it shows through (same note, "Stacking"). The owner's call, 17 Dec 2026.
- **The main window has a Minimize all button.** Beside its own minimize button, one click collapses every open
  window of the addon to its title bar (they all stay open and keep working); once everything open is collapsed it
  shows + and expands them all. Also `/<cmd> windows minimize | expand`. Section 11's note says how; Item Sniper
  1.168.0 is the worked example. The owner's call, 17 Dec 2026 (S16).
- **The main window has a Close all button** left of it (every window closes, as Escape does; also
  `/<cmd> windows close`), **and a button that opens a window closes it on a second click.** Section 11's notes say
  how. The owner's calls, 23 Dec 2026 (S29, S30).
- **No window runs off the screen.** A window is never taller than most of the screen; a list that grows (the
  settings above all) scrolls. Section 11 says how. The owner's call, 17 Dec 2026 (S17).
- **A saved window layout remembers each window minimized or expanded**, and loading it folds or expands each one
  to match (`research/WINDOW-LAYOUTS.md`). The owner's call, 17 Dec 2026 (S18).
- **Every addon shows its version in its settings window, and only there** (at the top, e.g. "My Addon v1.2.0"),
  not on the main window. Read it from the `.toc` so it never goes stale (section 2).
- **GitHub is the source of truth for every addon.** Work in the addon's repository, push to `main`, then deploy
  (copy) the addon folder to the owner's Drive folder, `G:\My Drive\Wow Add Ons\<Addon>` (the PC's AddOns folder
  is a junction to it, section 1). Do not edit the live folder and copy changes back afterwards.
- **Always push the newest version, without asking.** Whenever an addon changes, push it to the repository's `main`
  at once, then give the owner the download link,
  `https://github.com/usshadowop/<repo>/archive/refs/heads/main.zip`. The owner's call, 16 Dec 2026.
- **Clean up old release zips after a version is deployed.** Cloud chats cannot delete files in the Drive folder
  (device folder access cannot remove files there, and the Google Drive connector cannot trash files it did not
  create), so keep release and CurseForge zips in the Claude project's files (`/mnt/project-files/`), never in the
  Drive folder. If old zips turn up in the Drive folder, ask the owner to delete them by hand. The owner's call,
  16 Dec 2026.
- **Save tokens: hand routine work to cheaper models.** Give mechanical sub-work (bulk fetching, scraping, data
  extraction, sweeps over many files, simple edits, format conversion) to Haiku or Sonnet subagents, with a clear,
  narrow brief, and keep the main model for planning, design and hard debugging. Run a long browser lookup as one
  script inside the page and check on it rarely, not every few minutes.

How sure each point is:
- **[doc]** from Blizzard's API documentation for this client.
- **[source]** read in Blizzard's UI code for this client (the `forever` branch), not seen in the game.
- **[game]** measured in the game, with traces.
- **[sim]** shown only by the fake client (section 15), not yet checked in the game.
- **[unverified]** believed but not proven on a live server.

Everything was checked on one client build, so check a new build's UI source before relying on a detail.

**Where it comes from.** Item Sniper, `usshadowop/item_sniper` on GitHub. That repository is **private**: its links
below open for the owner when signed in to GitHub, and a Claude chat can follow them only with that repository
attached to the chat. Its source is the worked example for nearly every section (section 16 lists which file
shows what).

---

## 1. The client

- **Game:** World of Warcraft: Forever. Interface number **`16001`**, client build **1.60.1** (build 70862 on
  Nov 7 2026; the owner's `Wow.exe` reads 1.60.1.71346 on Dec 13 2026, and `.flavor.info` says `wowf`) [game].
  Read the number in game with `/dump select(4, GetBuildInfo())`.
- **AddOns folder:** `World of Warcraft\_forever_\Interface\AddOns\<AddonName>\`. The folder name must equal the
  `.toc` file's name. On the owner's PC that AddOns folder is a junction to `G:\My Drive\Wow Add Ons`, so writing
  an addon folder there installs it [game].
- **A `/reload` is enough after installing: no full game restart.** The owner, 2026-12-28: "You don't need a full
  game restart for a new addon, /reload works" **[game, the owner's report]**. He said it in answer to a chat that
  asked for a restart because an addon had gained a new file listed in its `.toc`, so do not ask him to restart for
  a new file or a new addon folder either; say "/reload". The general belief that the client reads `.toc` files only
  at startup is for other clients and does not hold here by his report. If a /reload ever does not pick something
  up, that is a finding to write down here with what it was.
- **Lua 5.1.** There is no `goto` and no integer division `//`. Bit operations are in the `bit` library.
- **Reference source:** the `forever` branch of `Gethe/wow-ui-source` on GitHub. It holds Blizzard's own UI code
  and the generated API documentation (`Blizzard_APIDocumentationGenerated`). Look there before guessing a
  signature. The "HasRestrictions" and "SecretArguments" flags are in those files.
- **Other addons worth reading for this client:** auxForever (auction house; it has a working buy path),
  Point Blank Sniper (ships a Forever `.toc`), TradeSkillMaster (`TSM_API`).
- **Items and data** are Classic-era (cloth, ore, vanilla vendors). The client does not know an item until it
  has been seen or loaded (see Items, section 8).

## 2. Addon skeleton

```
MyAddon/
  MyAddon.toc
  MyAddon.lua          -- core: namespace, defaults, events, slash command
  Feature.lua          -- one file per feature, loaded after the core
  Bindings.xml         -- key bindings; loaded by the client, NEVER listed in the .toc
```

`MyAddon.toc`:

```
## Interface: 16001
## Title: My Addon
## Notes: One line on what it does.
## Author: you
## Version: 0.1.0
## SavedVariables: MyAddonDB
## SavedVariablesPerCharacter: MyAddonCharDB
## IconTexture: Interface\Icons\INV_Misc_Spyglass_03

MyAddon.lua
Feature.lua
```

- `## IconTexture` is the icon the AddOns list shows; any `Interface\Icons\...` path works.
- `## Version` can be read in code: `C_AddOns.GetAddOnMetadata(ADDON_NAME, "Version")` [doc]. Show it at the top of
  the addon's settings window, never on the main window (owner's rule), e.g.
  `settings.Title:SetText(ADDON_TITLE .. " v" .. (C_AddOns.GetAddOnMetadata(ADDON_NAME, "Version") or "?"))`.
  A `/myaddon version` command is a good extra.
- Files load in `.toc` order, one after another, in one shared global space.

Core file pattern:

```lua
local ADDON_NAME = ...                 -- the folder name, given to every file
local MyAddon = {}
_G.MyAddon = MyAddon                   -- one global table; every other file hangs off it

local DEFAULTS = { sound = true, items = {} }
local db

local handlers = {}
local ev = CreateFrame("Frame")
ev:SetScript("OnEvent", function(_, event, ...) local h = handlers[event]; if h then h(...) end end)

function handlers.ADDON_LOADED(name)
	if name ~= ADDON_NAME then return end
	MyAddonDB = MyAddonDB or {}          -- SavedVariables exist only from ADDON_LOADED on
	db = MyAddonDB
	for k, v in pairs(DEFAULTS) do       -- fill in what an older build did not save
		if db[k] == nil then db[k] = type(v) == "table" and {} or v end
	end
	-- migrations: if (db.settingsVersion or 1) < 2 then ...; db.settingsVersion = 2 end
end
for event in pairs(handlers) do ev:RegisterEvent(event) end

SLASH_MYADDON1 = "/myaddon"
SlashCmdList.MYADDON = function(msg) --[[ parse msg ]] end
```

- A newer build fills in settings an older one did not save, and an older build ignores keys it does not know.
  So adding a setting never breaks anyone. Renaming one or changing what a value means needs a migration step.
- **Check every saved setting on load, not only fill in the missing ones.** Keep one list of options with their
  kind (tick box, number, gold, text) and limits, and at `ADDON_LOADED` walk it: read a number saved as text as
  a number, bring a value inside its limits, and put anything that cannot be read back to its default. A value
  saved by an older build (minutes where seconds are now wanted, a string where a number is) then mends itself
  instead of quietly doing the wrong thing. Worked example: `CB.CheckSettings` in crafting_buddy `Core.lua`. [sim]
- **A filter must say when it is not applied.** If something stays listed in spite of a filter (Crafting Buddy keeps
  ticked recipes in view so the queue is never hidden), mark it on the row and say why in its tooltip. Seen in
  game: a ticked recipe at a loss still listed under "Min profit 10s" looked like a broken filter or a bad saved
  value. [game]
- Keep separate saved tables for big or separate data (a scan log, a trace), so the user can delete them on
  their own.
- `PLAYER_LOGIN` fires after every addon has loaded. Set up the UI from saved settings there.
- `PLAYER_ENTERING_WORLD(isInitialLogin, isReloadingUi)` tells a fresh login from a `/reload`.

## 3. Restricted functions: what needs a key press or a click

**[doc]** Functions flagged `HasRestrictions = true` run only inside a **hardware event**: a key press, key
release or mouse click, including the mouse wheel through a binding. Called from a timer or an event handler,
they do nothing. On this client that includes:

- `C_AuctionHouse.PlaceBid`
- `C_AuctionHouse.StartCommoditiesPurchase`
- `C_AuctionHouse.PostCommodity`
- `C_AuctionHouse.PostItem`
- `C_AuctionHouse.CancelAuction`
- `C_PartyInfo.UninviteUnit`, `C_PartyInfo.ConvertToRaid`; `AddTradeMoney`, `SetTradeMoney`, `PickupTradeMoney`
  (`C_TradeInfo`). `AcceptTrade` is a global the game's Trade button calls [source]; it is not in the generated
  docs, so treat it as needing a press too [unverified]
- `C_ChatInfo.PerformEmote` (an emote such as `"STAND"`, also from an addon)
  A typed emote becomes its token through the global `hash_EmoteTokenList["/BOW"]` (upper case, with the slash), filled
  from `EMOTE<n>_CMD<m>` / `EMOTE<n>_TOKEN`; the chat box passes the typed name as `targetName` [source:
  `ChatFrameUtil.lua`, `ChatFrameEditBox.lua`]
- `C_ChatInfo.SendChatMessage` (all chat a player sends), `C_ChatInfo.PerformEmote(emoteName, targetName)` (`/wave`
  and every other emote) and `C_Ping.SendMacroPing` (`/ping`); targeting
  (`TargetUnit`) is protected outright and needs a secure button: `research/TARGET-AND-PING.md`
  To send on something the game reports during a click (`TRADE_REPLACE_ENCHANT(existing, replacement)`: their item in
  the trade window already has an enchant, a `SynchronousEvent` [source]), note it in the event and send from a
  `HookScript("OnClick")` on the button clicked (`TradeRecipientItem7ItemButton`), which is still inside the click; keep a
  box with a button for an event that comes later. The whisper goes out with the click [game, the owner's log,
  2026-12-30]; the two strings read as effects ("Agility +4"), not enchant names. The same hook works on
  `TradeFrameTradeButton` [game]. Worked example: Ench Seller Helper `Given.lua`.

`ConfirmCommoditiesPurchase` is **not** restricted, so it can run from the quote event.

**Which call was blocked?** The game's red box ("MyAddon has been blocked from an action only available to the
Blizzard UI") never names the call. **[doc]** Two events do: `ADDON_ACTION_FORBIDDEN` (addonName, functionName) is
that box, and `ADDON_ACTION_BLOCKED` (same arguments) is the silent kind. Listen for both and print the function
name in chat when `addonName` is yours, so the owner can paste it (Crafting Buddy 0.38.0 `Core.lua` does). The
stack behind it: `/console taintLog 1`, /reload, reproduce, then read `_forever_\Logs\taint.log`; the file does not
exist until that CVar is set.

**Never assign a Blizzard global, not even to itself.** **[game, Forever, 2026-12-20]** Crafting Buddy up to 0.49.0
had `SlashCmdList = SlashCmdList or {}`. That one line taints the game's slash command table, and every macro the
game runs afterwards looks its commands up there, so **another addon's** secure macro button (Ench Seller Helper's
Find: `/cleartarget`, `/targetexact`, `/tm`, `/ping` on a player) showed the red box **naming CraftingBuddy**. The box
names whoever tainted the path, not the addon whose button was clicked. Only add your key
(`SlashCmdList.MYADDON = ...`); the same goes for `UISpecialFrames`, `StaticPopupDialogs` and any other game table
(`table.insert` or a key, never `X = X or {}`). Crafting Buddy 0.49.1 fixed it (owner's screenshot; the fix itself
not yet seen in game). **[unverified]** Crafting Buddy's earlier finding (2026-12-17) that `/tm` on a **vendor NPC**
is blocked (`SetRaidTarget()` named) was most likely this same taint, not a rule about NPCs; the Vendor finder
still leaves the star off until that is tried again (`research/TARGET-AND-PING.md`).

**[doc]** `C_PartyInfo.InviteUnit(name)` (and `ConfirmInviteUnit`) have **no** `HasRestrictions` in Forever's
`PartyInfoDocumentation.lua` (only `RequiresValidInviteTarget`), so an addon may invite straight from a chat event
with no click. **[doc]** `C_PartyInfo.UninviteUnit` and `ConvertToRaid` **are** `HasRestrictions`: removing a member
or making a raid needs a key press, click or wheel tick. Invite not yet seen working in game; Ench Seller Helper 0.52.0's auto invite is the first to rely on it
([`Invite.lua`](https://github.com/usshadowop/Ench_seller_helper/blob/main/EnchSellerHelper/Invite.lua)). Any
whisper that follows still needs its own key press or click. `SetPropagateKeyboardInput` is `HasRestrictions` and
`EnableKeyboard` is protected, so a "send on the next key press anywhere" catch-all frame is not a safe shortcut.

The design that follows: **the addon does everything up to the restricted call** (searching, deciding, caching
the target), and **the user's press does only that call**, at once, reading the cached decision. Do not search
inside the press.

- **[game]** A key press and its release are two separate hardware events. A binding with `runOnUp="true"` gets
  both, so one keystroke gives two tries.
- Mouse wheel ticks are the fastest legitimate input. Bind them with an override binding to a button (below).
- OS key auto-repeat does not produce repeated events. Hardware macro repeaters are a Terms of Service risk, so
  do not use or suggest them.
- A restricted action is one request; one press posts or cancels one auction.

## 4. Key bindings

`Bindings.xml` (modern format):

```xml
<Bindings>
	<Binding name="MYADDON_ACTION" category="ADDONS" runOnUp="true">
		MyAddon_ActionPressed(keystate)
	</Binding>
</Bindings>
```

```lua
BINDING_NAME_MYADDON_ACTION = "My Addon: do the thing"   -- the text in Options > Keybindings > AddOns
-- bind from code (a Settings box or slash command):
if not InCombatLockdown() then SetBinding("F9", "MYADDON_ACTION"); SaveBindings(GetCurrentBindingSet()) end
```

**Temporary bindings, e.g. the mouse wheel while a window is open:**

```lua
local owner = CreateFrame("Frame")
local btn = CreateFrame("Button", "MyAddonWheelButton", UIParent)  -- a named button; a binding clicks it
btn:SetSize(1, 1); btn:SetPoint("TOPLEFT", UIParent, "TOPLEFT", -50, 50)
btn:RegisterForClicks("AnyDown", "AnyUp")
btn:SetScript("OnClick", function() MyAddon_ActionPressed() end)

local function Apply()
	if InCombatLockdown() then return end              -- bindings cannot change in combat
	ClearOverrideBindings(owner)
	if wanted then
		SetOverrideBindingClick(owner, true, "MOUSEWHEELUP", "MyAddonWheelButton")
		SetOverrideBindingClick(owner, true, "MOUSEWHEELDOWN", "MyAddonWheelButton")
		SetOverrideBindingClick(owner, true, "SHIFT-MOUSEWHEELUP", "MyAddonWheelButton") -- a modifier: bind it too
	end
end
-- call Apply when the state changes, and on PLAYER_REGEN_ENABLED (leaving combat)
```

- Frames that scroll (lists, chat) still take the wheel first. Only "free" scrolling over the world or
  non-scrolling frames reaches the binding.
- Give the wheel back (`ClearOverrideBindings`) when it is no longer wanted, e.g. when the auction house closes.
- Inside the handler, `IsShiftKeyDown()`, `IsControlKeyDown()` and `IsAltKeyDown()` tell which variant fired.

## 5. The auction house (C_AuctionHouse)

### Throttle and request budget

- **[doc]** Searches are "restricted to 100 calls per minute". The gate is
  `C_AuctionHouse.IsThrottledMessageSystemReady()`, plus the event `AUCTION_HOUSE_THROTTLED_SYSTEM_READY`. Also
  watch `AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED` and `AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED`.
- **[game]** **One gate is shared by every auction house message**: searches, posting, cancelling, your auctions,
  and the purchase request itself. Mixing kinds of request gains nothing. If one part of an addon sends flat out,
  every other part (and other addons) finds the gate closed.
- **[game]** The send-to-send cadence is about 0.58 to 0.65 s: the answer takes about 0.13 to 0.17 s, and the
  gate reopens about 0.4 to 0.5 s after it.
- **[game]** There is a **budget** behind it (five traces, 3,000 requests). Each request costs one and one comes
  back per second. With some left, the next request may go about 0.5 s after the answer. With the budget empty,
  that wait is 1.0 s two times in three, so exactly one request per second gets through. It holds about 220 to
  250 when full (`research/AUCTION-HOUSE-SPEED.md`, the third run), so scanning flat out empties it in about
  seven minutes; after that even a purchase waits the long second. Pace routine scanning to about
  one request per second and keep a reserve for what cannot wait.
- **[game, 1.60.1]** The auction house can stop answering a player, and the gate then stays shut. On 2027-01-01 no request was
  answered from about 21:20 to at least 21:48 UTC, through reopens of the auction house and two /reloads. The game's own
  Auctions tab hung on "Searching..." too. After each opening the first request (one `QueryOwnedAuctions`) already got no
  answer, and ten searches sent into the shut gate, one every 20 s, got none either: no addon was flooding it, and retrying
  does not help. The cause, and whether a relog clears it, are **[unverified]**. Say so on screen: a bare "checking..."
  looks like a hang.
- **[game, 1.60.1]** In that state `OWNED_AUCTIONS_UPDATED` still fires, with a list that lacks auctions the Auctions tab
  names. Do not count from it until something has been answered since `AUCTION_HOUSE_SHOW`
  (`AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED`, or the gate seen open); Crafting Buddy's `G.Answering`, Gate.lua.
- No event ever pushes other players' new listings. **Seeing a new listing always costs a request.**
- **[source] The game's own Sell tab greys Create Auction while the gate is closed.** `AuctionHouseSellFrameMixin:CanPostItem`
  (Blizzard_AuctionHouseSellFrame.lua, `forever` branch) returns false with `ERR_GENERIC_THROTTLE` ("doing that too
  fast") whenever `C_AuctionHouse.IsThrottledMessageSystemReady()` is false, re-checked at
  `AUCTION_HOUSE_THROTTLED_SYSTEM_READY` and `AUCTION_HOUSE_THROTTLED_MESSAGE_SENT`. **[game]** So an addon that reads the
  auction house in the background at the gate's pace (a whole-house browse paged out, one search after another) keeps
  the player from posting by hand: the owner saw Create Auction stay grey while Item Sniper was idle but neutral
  discovery scanned (2026-12-11). Background readers should stand back while the player uses the game's window. Item
  Sniper's `Core.ByHand` (ItemSniper.lua, 1.148.0) takes three signs, each cheap: the frame under the mouse is inside
  `AuctionHouseFrame` (`GetMouseFoci()[1]` on this client, `GetMouseFocus()` on older ones, walking `GetParent`),
  the keyboard focus (`GetCurrentKeyBoardFocus()`) is inside it, or a hand action there in the last 10 s, from
  `hooksecurefunc` on the frame's own methods **[source]**: `AuctionHouseFrame:SendBrowseQuery` (the search box and the
  category list), `:SetPostItem` (an item into the Sell tab), `:StartCommoditiesPurchase`, `.CommoditiesSellFrame` /
  `.ItemSellFrame` `:SetItem` and `:PostItem`, `.AuctionsFrame:CancelSelectedAuction`, `.ItemBuyFrame:PlaceBid` /
  `:BuyoutAuction`, `.BuyDialog:BuyNow`. The frame exists only once `Blizzard_AuctionHouseUI` has loaded (on demand):
  hook at `AUCTION_HOUSE_SHOW`, and only methods that exist (`hooksecurefunc` on a missing one errors). Not checked in
  game yet: that `GetMouseFoci` is the call on this client (the code falls back to `GetMouseFocus`, then
  `IsMouseOver`) **[unverified]**.
- **Sharing the gate inside one addon** (what Item Sniper settled on): one part owns it (the scan), every other
  part asks for a turn. A part that has waited 2 to 3 s for a turn gets the next one: the scan stands back once
  (`Flip.holdScan` in Item Sniper), unless a purchase or a match needs it. A window that needs many requests in a row
  (reading and cancelling your auctions) pauses everything else while it is open. Background readers check that
  nothing else is in flight before they send.
- **Sharing the gate between two addons** (Crafting Buddy 0.2.0 standing back for Item Sniper): one addon can see
  every auction house request another addon sends, without any interface between them, with `hooksecurefunc` on
  the sending functions of `C_AuctionHouse` (`SendBrowseQuery`, `SearchForItemKeys`, `SendSearchQuery`,
  `RefreshCommoditySearchResults`, `RefreshItemSearchResults`, `QueryOwnedAuctions`, `StartCommoditiesPurchase`,
  `PlaceBid`, `PostCommodity`, `PostItem`, `CancelAuction`, ...). Set a flag around your own calls so the hook can
  tell yours from theirs, and stand back for a few seconds after theirs (Crafting Buddy: 3 s). Secure hooks taint
  nothing. Worked example: [`Gate.lua`](https://github.com/usshadowop/crafting_buddy/blob/main/CraftingBuddy/Gate.lua).
  - **[game, Crafting Buddy 0.12.3]** The hook works, and it is too broad for anything the player is waiting on.
    Another addon may send in the background the whole time the auction house is open, with its windows closed
    (Item Sniper reads enchanting materials every 15 s, among others [source]). A Buy press that stood back for
    *any* other request sat on "another addon is using the auction house" press after press.
  - **Prevention:** stand back for "anyone sent lately" only in your own background work (price readers). A key
    press, and the reads a press is waiting for, wait only for `IsThrottledMessageSystemReady()` and for the other
    addon's real scan (ask it, e.g. `ItemSniper.IsScanning()`); never for its background requests.
  - **Name who you wait for.** In the hook, `debugstack()` holds the caller's file path
    (`Interface/AddOns/<Folder>/...`): take the first folder that is not yours (`Blizzard_*` is the game's own
    window) and put it, with the call's name, in the "waiting" message. Then the player can say who it is.
- A whole-house browse (`SendBrowseQuery`) and `SearchForItemKeys` both answer through `GetBrowseResults()`. Item
  Sniper treats it as one list that each answer replaces **[unverified]**, and never sends one while the other's
  pages may still arrive.
- **[game]** For about 0.3 s after `COMMODITY_PURCHASE_FAILED`, the server answers every request with
  `AUCTION_HOUSE_SHOW_ERROR` 10 (DatabaseError) and no data. Wait that long. A cancelled quote also echoes one
  DatabaseError about 0.1 s later. Map error numbers to names with `Enum.AuctionHouseError`.

### Searching

- **Item keys.** `C_AuctionHouse.MakeItemKey(itemID, itemLevel, itemSuffix)`.
  - **[game]** Forever files commodities under a key that **carries the item's level** (Wool Cloth 15, Silk
    Cloth 30). The key from the ID alone (level 0) is a different, empty key: it answers "none listed" while
    thousands are up. Take the exact key from a batch answer, or build it with the item's level.
  - For gear, the cleared key with `SendSellSearchQuery` lists every random-suffix version, as Blizzard's Sell
    tab does.
  - **Gear's rows can come after the first answer.** For an item that does not stack, `ITEM_SEARCH_RESULTS_UPDATED`
    may come with `GetNumItemSearchResults` 0, and the rows follow with `ITEM_SEARCH_RESULTS_ADDED`. Listen to both,
    and never conclude "none listed" from the first empty answer: wait a few seconds for the rows. [sim, from Item
    Sniper's fake client; Crafting Buddy's cancel check counted nobody ahead of a Dreamweave Circlet until it waited,
    game 0.45.3 → fix 0.45.4, fix not yet seen in game]
  - **An addon's search of the key the game's window is showing blanks that list.** In the game's Auctions tab, a
    Crafting Buddy search of the same gear key emptied the list (the first answer has no rows), and hovering it
    raised `Blizzard_AuctionHouseUtil.lua:53: attempt to index local 'rowData' (a nil value)` [game, Crafting Buddy
    0.45.4]. While `AuctionHouseFrame.AuctionsFrame` / `ItemBuyFrame` is shown and `HasSearchResults(key)` is true,
    read the rows the client already holds instead of searching again.
  - **The same `rowData` error on the Buy tab's item page** [game, 1.60.1, 2026-12-29]: scrolling an item's listings, the
    list showed blank striped rows and errored on each one crossed. The list makes its rows from a count, `TableBuilder`
    leaves a row empty when `GetItemSearchResultInfo` answers nil, and the tooltip code indexes it without looking
    [source, `forever`]. What made the client drop the listings is **[unverified]** (another request is the suspect).
    An addon can stop the error, not the blank list: wrap `lineOnEnterCallback` with the list's own
    `SetLineOnEnterCallback` and skip a nil row; only the tooltip path reads it. Worked example: `G.GuardLists` in
    crafting_buddy `Gate.lua` (0.73.2) [sim]. The list's refresh arrow searches again [source].
- **Batch:** `C_AuctionHouse.SearchForItemKeys(keys, sorts)` takes **up to 100 keys for one throttle slot**.
  - Read the answer at `AUCTION_HOUSE_BROWSE_RESULTS_UPDATED` (also `..._ADDED`) with `GetBrowseResults()`. Each
    row has `itemKey`, `minPrice` and `totalQuantity`: the lowest price and the total listed, nothing more.
  - **[game, interface 16001, 2026-12-22]** `minPrice` can be 9223372036854775807 (the largest 64-bit number) for an
    item with units listed: no price. Adding it up and formatting it with `%d` raises "integer overflow attempting to
    store 9.2233720368548e+18". Drop any price of 1e11 copper or more where it comes in. Why the game sends it is
    **[unverified]** (perhaps only bids without a buyout).
  - This is the one real speed lever: N items checked per request instead of one.
  - **[unverified]** The first answer may carry zero quantities (another author's report); ask again.
  - **[source]** Blizzard's Browse tab shows whatever browse answer arrives: `AuctionHouseBrowseResultsFrame` listens to
    `AUCTION_HOUSE_BROWSE_RESULTS_UPDATED` / `_ADDED` and reads `GetBrowseResults()` with no check of who asked
    (Blizzard_AuctionHouseBrowseResultsFrame.lua, `forever` branch). So an addon's `SearchForItemKeys` replaces the
    player's browse list with its own keys; tell the player, or send it when the list is empty (as the house opens).
  - **[doc]** `C_AuctionHouse.HasFullBrowseResults()` says whether more pages are due (`RequestMoreBrowseResults`);
    only then can a key missing from the answer be read as "none listed".
  - **Listen to both events when you page.** The first page comes with `..._UPDATED`; the pages asked for with
    `RequestMoreBrowseResults` come with `..._ADDED` (payload: the rows added **[doc]**). AH Scanner 0.2.0 registered
    only `_UPDATED`: every whole-house pass stalled after page one, 2,313 times in 5.5 hours, and nothing was recorded.
    The game's log fits that and the same stall was reproduced on the fake client; the fix is not yet tried in game
    **[game, 1.60.1, 2026-12-23, cause inferred]**. A fake client that answers later pages with `_UPDATED` hides it.
- **Detailed search of one item** (every price row, with units):
  - First time: `SendSearchQuery(itemKey, sorts, separateOwnerItems)`.
  - After that: `RefreshCommoditySearchResults(itemID)` or `RefreshItemSearchResults(itemKey)`. `SendSearchQuery`
    on a key the client already holds may answer from cache. **`Refresh*` is the call that goes back to the
    server.**
  - **Refresh only what `C_AuctionHouse.HasSearchResults(itemKey)` says is held.** Having searched an item once
    is not enough: once anything else was searched (your own reader, another addon, the player), a refresh of the
    old item most likely got no answer at all: an addon that refreshed blindly and waited for its rows waited for
    good (seen in game with Crafting Buddy 0.12.1 and Wool Cloth; the cause is inferred, not traced) [unverified]. Item Sniper checks `HasSearchResults` first and searches otherwise [source]. Also give every
    read a timeout: no answer in a few seconds, send a fresh `SendSearchQuery` and move on after a second miss.
  - `sorts = { { sortOrder = Enum.AuctionHouseSortOrder.Price, reverseSort = false } }`.
- **Reading commodity rows:**
  - Use `GetNumCommoditySearchResults(itemID)`, then `GetCommoditySearchResultInfo(itemID, i)`. Fields:
    `unitPrice`, `quantity`, `auctionID`, `containsOwnerItem`, `numOwnerItems`, `totalNumberOfOwners`.
  - **[game]** On Forever, `COMMODITY_SEARCH_RESULTS_UPDATED` names the item **while its rows are still empty**
    (0 rows read where 42 arrived). The rows are there at **`COMMODITY_SEARCH_RESULTS_RECEIVED`**, which carries
    no item ID: remember which item you asked for. Blizzard's own list waits for RECEIVED too.
  - **[game]** A refresh empties the client's rows when it is sent, and UPDATED fires again about 0.3 s after
    the answer.
- **[doc] What other players' rows carry** (forever branch, build 1.60.1 (71139)): `CommoditySearchResultInfo` has
  `auctionID`, `quantity`, `unitPrice`, `owners` (seller names; `"player"` is you), `totalNumberOfOwners` and
  `timeLeftSeconds`, which may be nil. Blizzard's own commodity buy and sell lists show no time left at all
  (a Seller column, yes), so it is most likely empty for other players' auctions **[unverified]**.
  `ItemSearchResultInfo` (gear) always has `timeLeft`, an `Enum.AuctionHouseTimeLeftBand` (Short, Medium, Long,
  VeryLong; `C_AuctionHouse.GetTimeLeftBandInfo(band)` gives its seconds), shown in Blizzard's gear buy list.
  It also has `owners` and `totalNumberOfOwners`. **[game]** A row is one price with the pieces listed at it:
  `quantity` is how many pieces, `owners` who listed them (4 pieces, 4 sellers on a Blueprint row), and
  `buyoutAmount` is the price of **one** piece, as Blizzard's list shows it. Dividing it by `quantity` is wrong
  (Item Sniper 1.74.0 and AH Cold Call 0.1.1 both fixed that). **[source]** Blizzard's gear buy list shows no Seller column, but its row tooltip lists sellers from
  `owners` (`AuctionHouseUtil.AddSellersToTooltip`). Whether the server fills `owners` on every row is not checked
  in game.
- **[source] Blizzard's item page** (forever branch, `Blizzard_AuctionHouseUI`, load on demand): gear and recipes
  open `AuctionHouseFrame.ItemBuyFrame` (its `itemKey` field is the item shown), stackables open
  `AuctionHouseFrame.CommoditiesBuyFrame` (`:GetItemID()`). Both have a `.BackButton`, a good anchor for an addon's
  button. The rows they hold can be read without a request. When the server sent only part of them,
  `C_AuctionHouse.HasFull{Item,Commodity}SearchResults` is false, and `RequestMore{Item,Commodity}SearchResults`
  asks for the next page (Blizzard's list does it when scrolled; answer `ITEM_SEARCH_RESULTS_ADDED` /
  `COMMODITY_SEARCH_RESULTS_ADDED`). AH Cold Call's
  [`Scan.lua`](https://github.com/usshadowop/AH_cold_call/blob/main/AHColdCall/Scan.lua) is a worked example.
- **[doc] `C_AuctionHouse.ReplicateItems`** exists on Forever ("in place of an 'allItem' QueryAuctionItems"):
  every auction of the house, read with `GetNumReplicateItems` / `GetReplicateItemInfo(i)` (count, buyout, owner,
  itemID, no auction number) and `GetReplicateItemTimeLeft(i)` (a band). Its cooldown and size on Forever are not
  measured; Item Sniper does not use it.
- **Gear rows:** `GetNumItemSearchResults(itemKey)` and `GetItemSearchResultInfo(itemKey, i)`, read at
  `ITEM_SEARCH_RESULTS_UPDATED` / `..._ADDED`. After your own buyout the server re-sends that item's results
  unasked; commodities get no such push.
- **Item names from keys:** `GetItemKeyInfo(itemKey)` can be nil until `ITEM_KEY_ITEM_INFO_RECEIVED`.
- **Read results inside the event, synchronously**, and cache the decision. Then a match is known in the frame
  it arrives, and the press can act on it at once.
- **[game]** At one price, listings keep an order of their own, and **buyers are served from the top down**.
  Your auction at the lowest price is not first if others' units at that price stand above yours. An empty answer
  for an item you have up is no answer: wait or ask again, never conclude from it.

### Buying

- **Commodities** (stackables: cloth, ore, herbs) are two steps:
  1. `StartCommoditiesPurchase(itemID, qty)`, which is restricted.
  2. `COMMODITY_PRICE_UPDATED(unitPrice, totalPrice)` arrives with the quote, then
     `ConfirmCommoditiesPurchase(itemID, qty)` (not restricted) or `CancelCommoditiesPurchase()`. Also handle
     `COMMODITY_PRICE_UNAVAILABLE`.
  3. Then `COMMODITY_PURCHASE_SUCCEEDED`, `COMMODITY_PURCHASED(itemID, qty)` or `COMMODITY_PURCHASE_FAILED`.

  Details:
  - The server fills from the cheapest units first.
  - **[game]** The quote comes about 0.6 s after the start, and success about 0.85 to 1.0 s after the confirm.
  - `unitPrice` in the quote is the **average** (total / qty, rounded down), not the dearest unit. Guard with
    `totalPrice`.
  - **[game]** A purchase is **all or nothing**: if anyone buys one quoted unit before the confirm is carried
    out, the whole purchase fails. Asking for slightly fewer than are there (hold back about 10%) makes it stand.
  - **[game]** The success event does not say which item it is for, and a slow purchase can overlap the next
    one. Keep a list of open purchases.
  - A purchase is a throttled message: no search goes out while its quote is on the way.
  - Your gold may cover only part; buy what it covers.
  - **[game, 2026-12-21, three cases]** The chat line "You won an auction for [item]xN for <total>" after a
    commodity purchase shows the RIGHT quantity but a STALE item name and total, taken from an earlier purchase:
    three 1-unit Runecloth buys right after 46 Raptor Hide for 91s68c printed as "[Raptor Hide]x1 for 91s68c";
    a Thick Spider's Silk for 6s after 12 Lesser Moonstone for 72s printed as "[Lesser Moonstone]x1 for 72s";
    three single Small Lustrous Pearls at 2s each after a 3-stack for 6s printed as "x1 for 6s 00c"; four 20-stacks
    of Runecloth bought at 84s40c each printed as "x20 for 1g 00s" (the total of a quote that was REFUSED just
    before: the line can carry a cancelled quote's total). The addon's
    log, the gold and the mails (one "Auction won" mail per purchase) showed the real purchases. Count purchases
    and prices from your own events, never from that line.
- **Gear:** `PlaceBid(auctionID, buyoutAmount)` buys the exact listing. `AUCTION_HOUSE_PURCHASE_COMPLETED(auctionID)`
  follows.
- The game's own "won" line for a commodity has name and quantity only (`ERR_AUCTION_COMMODITY_WON_S`).

### Posting

```lua
local loc = ItemLocation:CreateFromBagAndSlot(bag, slot)
local ok, valid = pcall(C_AuctionHouse.IsSellItemValid, loc, false)
local deposit = C_AuctionHouse.CalculateCommodityDeposit(itemID, duration, qty)   -- or CalculateItemDeposit(loc, duration, 1)
local needsConfirmation = C_AuctionHouse.PostCommodity(loc, duration, qty, unitPrice)   -- restricted
-- gear: C_AuctionHouse.PostItem(loc, duration, 1, bidOrNil, buyout)
```

- `duration` is 1, 2 or 3, shortest to longest: **2, 8 and 24 hours on this client**. The game's names are
  `AUCTION_DURATION_ONE/TWO/THREE` ("2 Hours"); read the hours from them rather than hard-coding them.
- A truthy return means the house wants confirmation: the price is far under what it is listed for, and the
  popup `AUCTION_HOUSE_POST_WARNING` shows. Then `ConfirmPostCommodity` / `ConfirmPostItem`, or hide the popup
  and do not post.
- `AUCTION_HOUSE_AUCTION_CREATED(auctionID)` on success, `AUCTION_HOUSE_POST_ERROR` on failure.
- **An item the house does not take is refused inside the call:** `AUCTION_HOUSE_SHOW_ERROR(err)` fires before
  `PostItem` returns, the return is not truthy, and no `AUCTION_CREATED` follows **[game, 1.60.1]**. Ask
  `IsSellItemValid` first (it said no for the same items **[game]**) and clear what you noted as posted. Seen on
  every piece of armour from one character's bags while stackables went up; it was damaged, and damaged
  gear cannot be auctioned until repaired **[game, 1.60.1]** (`C_Container.GetContainerItemDurability(bag, slot)` tells).
- **The house's cut is 5%** of a sale at your faction's house, **15% at the neutral one** (Booty Bay, Gadgetzan,
  Everlook, one shared market) **[unverified: owner and Forever guides]**. The game does not say which house is open:
  `AUCTION_HOUSE_SHOW` has no payload and `C_AuctionHouse` no call for it **[doc]**; tell it from the zone (Item
  Sniper: `House.lua`).
- The deposit comes back only with a sale; it is lost when an auction runs out or is cancelled.
- To see posts made by the game's own UI or other addons, use `hooksecurefunc(C_AuctionHouse, "PostCommodity", fn)`.
  The same works for `PostItem`, `ConfirmPost*` and `CancelAuction`. Secure hooks taint nothing.

### Your auctions and cancelling

- `C_AuctionHouse.QueryOwnedAuctions(sorts)` (one request), then `OWNED_AUCTIONS_UPDATED`, then
  `GetNumOwnedAuctions()` and `GetOwnedAuctionInfo(i)`. Fields: `auctionID`, `itemKey`, `quantity`,
  `buyoutAmount`, `bidAmount`, `status`, `timeLeftSeconds`, `timeLeft`, `bidder`.
- **`status == Enum.AuctionStatus.Sold`** means sold, with the gold on its way. **[game]** The game keeps these
  rows for about **an hour** ("Sold ... Incoming Amount"), then mails the gold. That is how to count a sale
  before its mail is taken.
- Cancelling: `C_AuctionHouse.CanCancelAuction(id)`, then `C_AuctionHouse.CancelAuction(id)` (restricted, one
  per press). The units come back by mail.
- **[game, Forever 2026-12-21/23]** The list read in the first second after the house opens, and the one that
  comes a second after a post, can be short: auctions up for sale were missing from the first (5 Heavy Woolen
  Cloaks, 3 Dreamweave Vests), the auction just posted from the second. Anything that acts on "this item is not
  up" (writing off stock, counting units as gone) should wait for two reads a minute apart that agree, or for a
  read that no open or post preceded within a few seconds. Crafting Buddy 0.67.0 does the former (`Sales.lua`).
  Whether the short list is the client's cached list of the last visit or an answer that arrived before the
  server knew the post is not known.
- **[game]** The game can report an auction as cancelled that nobody cancelled: right after a post of the same
  item at the same price, presumably folding the new post into the old auction. Track which cancels were really
  asked for (hook `CancelAuction`).
- **[game]** The reverse happens too: a cancel that went through without an `AUCTION_CANCELED` carrying its number
  within 5 s (the auction was gone from the next list read). Whether the event was missing or carried another
  number is not known yet. Don't rely on the event alone: when it is late, read `QueryOwnedAuctions`, and an
  auction a cancel was asked for that the list no longer has was cancelled (sold ones stay on it, as sold).
- **[sim, not yet checked in game]** A cancel need not wait for the one before to be confirmed: the gate takes the
  next like any request (about 0.65 s apart), and one list read settles all that `AUCTION_CANCELED` missed. Item
  Sniper does it this way from 1.132.0; waiting for each confirmation made a run of cancels about twice as slow.
- To find which of many stackable auctions are undercut, one `SearchForItemKeys` for all of them gives each item's
  lowest price: lower than your cheapest auction of it means somebody else is ahead. Ties need the item's own rows.

### Auction house events worth registering

`AUCTION_HOUSE_SHOW`, `AUCTION_HOUSE_CLOSED` (drop everything in flight: no answer comes once it is closed),
`AUCTION_HOUSE_THROTTLED_SYSTEM_READY`, `AUCTION_HOUSE_NEW_RESULTS_RECEIVED`, `AUCTION_HOUSE_BROWSE_RESULTS_UPDATED`,
`COMMODITY_SEARCH_RESULTS_UPDATED` / `_ADDED` / `_RECEIVED`, `ITEM_SEARCH_RESULTS_UPDATED` / `_ADDED`,
`COMMODITY_PRICE_UPDATED`, `COMMODITY_PURCHASE_SUCCEEDED` / `_FAILED`, `COMMODITY_PURCHASED`,
`AUCTION_HOUSE_PURCHASE_COMPLETED`, `AUCTION_HOUSE_AUCTION_CREATED`, `AUCTION_HOUSE_POST_ERROR`,
`AUCTION_HOUSE_SHOW_ERROR`, `OWNED_AUCTIONS_UPDATED`.

## 6. The bank

- **[doc]** Forever's bank is the tabbed one (forever branch, `Camelot/BankFrame.lua`): `C_Bank.FetchPurchasedBankTabData(Enum.BankType.Character)`
  (and `.Account` for the account bank) lists the tabs bought, each with an `ID` that is a container for
  `C_Container.GetContainerNumSlots` / `GetContainerItemID` / `GetContainerItemInfo`. Not `BANK_CONTAINER` and bank
  bags as in Classic.
- An addon sees the bank only while it is open (`BANKFRAME_OPENED` to `BANKFRAME_CLOSED`); keep a reading if you need
  it later (Item Sniper: `Bank.lua`). Never let a reading that found no slots replace a good one.
- **Taking items out** (Crafting Buddy 0.92.0: `BankPull.lua`): `C_Container.SplitContainerItem(bag, slot, n)` for part of a
  stack or `PickupContainerItem(bag, slot)` for all of it, then `PickupContainerItem` on the target slot. Neither lists
  a restriction [doc, 1.60.1], so no key press should be needed [unverified in game]. One move at a time: wait until the
  target shows the units unlocked. Do not use `UseContainerItem`: with the bank gone it uses the item. Containers:
  character tabs 6 to 14, account tabs 15 on (`Enum.BagIndex`) [doc]. A profession bag takes its own kind only
  (`GetContainerNumFreeSlots`' second value against `C_Item.GetItemFamily`).

## 7. The mailbox

- `GetInboxNumItems()` gives the mail count.
- `GetInboxHeaderInfo(i)` returns
  `_, _, sender, subject, money, CODAmount, daysLeft, itemCount, wasRead, wasReturned, textCreated, canReply`.
  A 13th value is `isGM`.
- **[source]** `GetInboxText(i)` returns `bodyText, stationeryID1, stationeryID2, isTakeable, isInvoice, isConsortium` (client file
  `Blizzard_MailFrame/MailFrame.lua`, build 1.60.1.71619). The mail window calls it when a mail is opened and on each redraw, so
  `hooksecurefunc("GetInboxText", ...)` sees every opened letter without the addon opening one itself.
- **Letters from people and events** (Greatfather Winter): [game] the Reply button is grey and the subject can be blank (Jon's
  screenshot, 26 Dec 2026), which by the source means `canReply` is false. [unverified] A mail from a player has `canReply`
  true or `CanComplainInboxItem(i)` true. Worked example: `Mail.lua` in usshadowop/my_little_library.
- `GetInboxInvoiceInfo(i)` returns `invoiceType, itemName, playerName, bid, buyout, deposit, consignment, ..., count`.
  `invoiceType` is `"seller"` for your sale and `"buyer"` for something you won.
- `GetInboxItem(i, attachment)` returns `name, itemID, texture, count, ...`.
- Returned auctions have no invoice. Know them by the subject: build patterns from the globals
  `AUCTION_EXPIRED_MAIL_SUBJECT` and `AUCTION_REMOVED_MAIL_SUBJECT` (format strings with `%s`). Compare
  **without case**: the client writes "Auction Expired: Item name (#)" with capitals.
- **Count when the thing arrives, not when it is asked for.** Hook what the game's mail window and its Open All
  button call: `hooksecurefunc("TakeInboxMoney", ...)`, `"TakeInboxItem"` and `"AutoLootMailItem"`. Then count a
  sale when `PLAYER_MONEY` shows the gold, and returned items when `BAG_UPDATE_DELAYED` shows them in the bags.
  A refused take (bags full) then counts nothing, a double click counts once, and three identical mails count
  three times.
- **One mail can be taken several times in a row [game, saved files read 2026-12-26].** The take call repeats while the
  mail is still in the inbox, also after its gold has come. A record that starts a new claim on each call counts the
  sale again, and the second claim then uses up the next mail's gold, so later sales are lost. Remember each mail
  already counted until the inbox shows it gone; or count from the inbox itself: read it on every
  `MAIL_INBOX_UPDATE` and before a take, and book what left it (Crafting Buddy's `Sales.lua`, Item Sniper's
  `Record.lua`).
- **Match a sale to one already seen by price as well as units.** Two auctions of the same item and stack at different
  prices are otherwise taken for one another, and one of them is never booked.
- **Items taken from a mail also print the "You receive item" loot line [game, saved files read 2026-12-26]**: a record
  of loot has to leave out what the mailbox gave.
- **[source] Filling in a mail** (forever branch, `Blizzard_MailFrame/MailFrame.lua`): `MailFrameTab_OnClick(nil, 2)`
  opens the Send Mail tab; the boxes are `SendMailNameEditBox`, `SendMailSubjectEditBox` and `SendMailBodyEditBox`.
  Its Send button calls `SendMail(name, subject, body)`, then `MAIL_SEND_SUCCESS` or `MAIL_FAILED`. Hook `SendMail`
  and wait for `MAIL_SEND_SUCCESS` to know a mail really went out. Not yet checked in game (AH Cold Call
  [`MailPanel.lua`](https://github.com/usshadowop/AH_cold_call/blob/main/AHColdCall/MailPanel.lua)).
- **[source] A button on the mail window** (forever branch, `Blizzard_MailFrame`): the mail window is not load on demand, so
  `MailFrame` exists at `PLAYER_LOGIN`. By the XML, the strip under its bottom edge, right of the two tabs, is free on
  both tabs: `SetPoint("TOPRIGHT", MailFrame, "BOTTOMRIGHT", -4, -2)`. Not yet seen in game (AH Cold Call 0.5.0).
- Events: `MAIL_SHOW`, `MAIL_INBOX_UPDATE`, `MAIL_CLOSED`. The inbox is only readable while the mailbox is open,
  and a mail taken with the addon off is never seen.

## 8. Items, bags, vendors, loot

- **`C_Item.GetItemInfo(id)`** returns nil until the client has the item.
  - **[game, 2027-01-02]** A window reopened at login (from `ADDON_LOADED`) can find no names even for items seen many
    times before. Ask for the missing ones and redraw on `ITEM_DATA_LOAD_RESULT`; ask again at
    `PLAYER_ENTERING_WORLD`, since a request made while loading may get no answer [unverified].
  - Returns in order: `name, link, quality, itemLevel, minLevel, type, subType, stackCount, equipLoc, texture,`
    **`sellPrice` (11th)**`, classID, subclassID,` **`bindType` (14th)**`, ...`
  - Ask for it with `C_Item.RequestLoadItemDataByID(id)`; it answers with `ITEM_DATA_LOAD_RESULT(itemID, success)`.
  - **[game]** For an item already cached, `ITEM_DATA_LOAD_RESULT` fires **inside the request call**. A handler
    that asks again (e.g. for an item with no vendor price) recurses until "C stack overflow". Throttle requests
    per item (one per few seconds).
  - `C_Item.GetItemInfoInstant(linkOrIdOrName)` needs no server data; it gives the itemID from a link. Its 6th
    return is the class: a quest item is `Enum.ItemClass.Questitem` (12) **[doc]**.
- **Tooltip text without scanning a GameTooltip [doc]** (`TooltipInfoDocumentation.lua`, forever branch):
  `C_TooltipInfo.GetBagItem(bag, slot)`, `C_TooltipInfo.GetHyperlink(link)` and `C_TooltipInfo.GetItemByID(id)`
  each return a table whose `data.lines` have `leftText` and `type`. `Enum.TooltipDataLineType.FlavorText` (37) is
  the yellow quoted flavour line; **[unverified in game]** that vanilla-era items set it, so a line wholly in quotes
  is a safer sign. Other useful lines to match against the client's globals: `ITEM_READABLE` ("<Right Click to
  Read>"), `ITEM_BIND_QUEST`, `ITEM_STARTS_QUEST`. Expect empty lines until the item's data has reached the client,
  and try again a few seconds later. Worked example: My Little Library.
- **[game]** Resolving thousands of names in one frame stalls the game and trips **Blizzard's per-addon
  execution limit**. Spread such work over frames (a few per `OnUpdate`), and filter or sort on what is already
  known.
- **[game] The reagent bag (bag 5).** On Forever `NUM_TOTAL_EQUIPPED_BAG_SLOTS` is `NUM_BAG_SLOTS` (4) plus
  `NUM_REAGENTBAG_SLOTS`: bag 5 is the reagent bag. Its items are in your bags, but the auction house does not take them
  from there: `C_AuctionHouse.IsSellItemValid` raises an error ("bad argument #1") for such a location instead of
  answering false. Call it (and `GetItemCommodityStatus`, `GetAvailablePostCount`) in a `pcall`, take a failed call as
  a no, and post from bags 0 to `NUM_BAG_SLOTS`.
- **Bags:** use `C_Container.GetContainerNumSlots(bag)` for bags 0 to 4, `C_Container.GetContainerItemID(bag, slot)`
  and `C_Container.GetContainerItemInfo(bag, slot)` (a table with `stackCount`, `hyperlink`, `isLocked`, ...).
  Listen for `BAG_UPDATE_DELAYED` (once after a burst), not `BAG_UPDATE`. The bank is readable only while open
  (`BANKFRAME_OPENED`, `PLAYERBANKSLOTS_CHANGED`, `BANKFRAME_CLOSED`).
- **Selling to a vendor:** with the merchant window open, `C_Container.UseContainerItem(bag, slot)` sells the slot's
  stack, as a right-click does. **[doc]** It has no `HasRestrictions` in Forever's API documentation; Item Sniper
  still starts selling from a click and sells one stack every quarter second **[unverified in game]**.
- **A button on the vendor window:** Forever loads the Mainline `MerchantFrame.xml`; the free strip is at the top, 106 wide, from
  the portrait (x 62) to the filter drop-down (152 wide, right edge -11), y -32, above the items at -69 [source, forever
  branch, 1.60.1.71619; not yet seen in game]. TSM's own vendor window moves `MerchantFrame` off the screen and its children with it
  [source, TSM `Move.lua`]. Item Sniper's `VS.merchantButton` is the example.
- **Vendor purchases:** `hooksecurefunc("BuyMerchantItem", function(index, qty) ... end)` together with
  `C_MerchantFrame.GetItemInfo(index)` and `GetMerchantItemID(index)`.
- **Reading a vendor's items: `C_MerchantFrame.GetItemInfo(index)`, never `GetMerchantItemInfo`.** It returns a
  table: `name`, `texture`, `price` (of one purchase), `stackCount` (units per purchase), `numAvailable` (-1: no
  limit), `isPurchasable`, `isUsable`, `hasExtendedCost`, `currencyID`, `spellID` [doc, forever branch
  MerchantFrameDocumentation]. The old global `GetMerchantItemInfo` is still *there* on Forever, so a check like
  `if GetMerchantItemInfo then` passes, but calling it fails: "attempt to call a nil value" [game, Crafting Buddy
  0.12.4]. Item Sniper's `Craft.lua` and `Other.lua` still call the old one.
- **Prevention for any API call:** look it up in the forever branch's `Blizzard_APIDocumentationGenerated` before
  using it, not in older addons or memory. That a global exists does not prove it works. Prefer the `C_` namespaced
  call, and guard an old global with `pcall`. Make the fake client match the game: there, `GetMerchantItemInfo`
  raises the same error, so a test catches any use of it.
- **Loot, crafting, quest rewards:** read `CHAT_MSG_LOOT` lines with patterns built from the client's globals:
  - Loot: `LOOT_ITEM_SELF`, `LOOT_ITEM_SELF_MULTIPLE`.
  - Pushed items: `LOOT_ITEM_PUSHED_SELF`, `LOOT_ITEM_PUSHED_SELF_MULTIPLE`.
  - Crafted: `LOOT_ITEM_CREATED_SELF`, `LOOT_ITEM_CREATED_SELF_MULTIPLE`.
  - `QUEST_TURNED_IN` fires when a quest is handed in.
- Soulbound items (bind on pickup, quest items) cannot be sold: check `bindType` and `C_AuctionHouse.IsSellItemValid`.
- **Ask `IsSellItemValid` per slot, not per item id.** Two of one item need not be alike: one slot can be refused while
  another holding the same item is taken. Seen with Minor Wizard Oil, an item with charges **[game]**; that the refused
  one had charges used is worked out, not seen **[unverified]**. Pick the first slot that is taken, and count only those.

## 9. Chat

- `DEFAULT_CHAT_FRAME:AddMessage(text, r, g, b)` writes a line. It is **not a chat message type**, so the game's
  per-tab settings cannot move it. To give the addon its own tab, let the user make the tab and pick it by name;
  **do not create or change chat windows from code**, because that taints the game's chat code.
- `ChatFrameUtil.AddMessageEventFilter("CHAT_MSG_SYSTEM", fn)` filters system lines (return true to hide). This
  taints nothing. **[source]** On Forever 1.60.1 the old name `ChatFrame_AddMessageEventFilter` lives in
  `Blizzard_DeprecatedChatInfo`, which defines it only while the CVar `loadDeprecationFallbacks` is on (off to start
  with). Use `ChatFrameUtil.AddMessageEventFilter`, falling back to the old name. The filter is not called for a line
  whose arguments addons may not read (`canaccessvalue`).
- **[source]** Forever's UI code never prints "A buyer has been found for your auction of ..." itself
  (`ChatFrameUtil.GetAuctionHouseNotificationText` is defined but unused), so it most likely comes as
  `CHAT_MSG_SYSTEM`. **[unverified]** In one owner's log (25 Dec 2026 to 2 Jan 2027, over 100 sales) an addon matching it
  there by the bare item name never recorded one: it may come with an item link or another way. Do not rely on it alone;
  the Sold rows of the owned auctions list do work. **[source]** The "You won an auction for ..." line for a commodity is the game's own
  AuctionHouseFrame: on the event `AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION` (args: name, quantity) it writes
  `ERR_AUCTION_COMMODITY_WON_S` with `ChatFrameUtil.AddSystemMessage`, which is `DEFAULT_CHAT_FRAME:AddMessage`
  (`Blizzard_AuctionHouseFrame.lua`, `AuctionHouseFrameMixin:OnEvent`). That event is in the frame's OnShow list
  and is unregistered in OnHide, so the line is printed only while the game's auction house window is shown: a
  notification that arrives after it closed prints nothing, and no addon sees it unless it registers the event
  itself. **[game, 2026-12-21]** The line is written straight into the window (not a system message): with chat
  time stamps off it reads "You won an auction for [Raptor Hide]x46 for 91s 68c", and one purchase can print
  several lines, some repeating the quantity and total. Item Sniper does both (the filter, and a wrapper on each
  chat frame's `AddMessage`, put on again if something replaces it); `/snipe chat test` says which way the lines
  really came.
- **Game text as patterns.** The globals hold format strings: `ERR_AUCTION_SOLD_S`, `ERR_AUCTION_WON_S`,
  `ERR_AUCTION_OUTBID_S`, `ERR_AUCTION_EXPIRED_S`, `ERR_AUCTION_STARTED`, `ERR_AUCTION_REMOVED`, `LOOT_ITEM_*`.
  To turn one into a pattern:
  - Escape `( ) . + - * ? [ ] ^ $` with `%`.
  - Replace `%s` with `.+` and `%d` with `%d+`.
  - **Do not anchor** with `^`: with chat timestamps on, a line starts with the time and colour codes.
  - Keep an English copy beside the client's text in case a global is missing.
- Other addons print their own lines, e.g. TradeSkillMaster: "Your auction of %s has sold for %s!".

## 10. Secret values

The client can hand an addon **secret values**: numbers or strings it may pass on but not read, compare or
print. Guard anything that comes from the game before comparing it:

```lua
local function IsSecret(v) return issecretvalue and issecretvalue(v) end
if IsSecret(price) then --[[ skip the comparison; let the server decide ]] end
```

None were seen on auction prices on this build, but code that compares prices must not error if they appear.

The quest giver's GUID can be secret: `UnitGUID("questnpc") or UnitGUID("npc")` with a quest detail window open
returned a value that raised "attempted to index a table that cannot be indexed with secret keys" when used as a
table key [game, 1.60.1]. Treat a secret GUID or NPC name as missing (check `issecretvalue`, and `canaccessvalue`
where it exists) before using it as a key, comparing it or splitting it.

## 11. UI building blocks

- **Templates:** `UIPanelButtonTemplate` (button), `UICheckButtonTemplate` (tick box), `InputBoxTemplate` (edit
  box), `UIPanelCloseButton` (the X), and `BackdropTemplate` for a frame with a backdrop. Create it with
  `CreateFrame("Frame", name, parent, BackdropTemplateMixin and "BackdropTemplate" or nil)`.
- **An edit box with a Save button beside it:** the click on the button takes the keyboard focus from the box first,
  so the box's `OnEditFocusLost` runs before the button's `OnClick` [game, Crafting Buddy 0.66.0]. A box that refills
  itself on focus loss (with the value in use) hands the button the old value, not what was typed. Refill such a box
  only on show, or only when it is empty or holds an already-saved value; Enter and the button then read the same
  text (Crafting Buddy `Layouts.lua`, 0.66.1).
- **Lists with columns (S34):** every column can be shown and hidden by the player. Copy `templates/Columns.lua`;
  `research/COLUMNS.md` says how. Anchor each cell to its row with one anchor and a width.
- **Options:** a cog by the X opening a pop-up menu (`MenuUtil.CreateContextMenu`), and a page under Options >
  AddOns (`Settings.RegisterVerticalLayoutCategory`, `Settings.RegisterAddOnCategory`). Every addon has both; see
  `research/OPTIONS-MENUS.md`. Forever has no `InterfaceOptions_AddCategory` [source].
- **Escape closes the addon** (S21, the owner's rule for every addon): every window the addon has, the main one
  too, is in `UISpecialFrames` (`table.insert(UISpecialFrames, "MyAddonFrame")`), so one press of Escape closes them
  all and, by S20, the addon goes to sleep. Escape is how the owner leaves the auction house; what the addon was
  doing (a scan, a reading) stops with its windows, as the Asleep rule says.
  - One press hides every shown frame named in `UISpecialFrames` (the game's `CloseSpecialWindows`), not one at a
    time; each frame's `OnHide` runs [doc, general; sim]. Item Sniper's windows that were in the list closed on
    Escape in game [game, 1.146.0]. Child frames (a drop-down parented to a window) hide with their parent: only
    top-level windows (parent `UIParent`) need the entry.
  - A window that remembers whether it was open (shown again at login) must forget it in `OnHide` too, not only in
    its X button, or Escape leaves it coming back at the next login. Keep the pause's hiding apart from it (a paused
    addon hides its windows and brings them back on resume).
  - A window that holds a **secure button** (one that casts) cannot be in the list: the game would try to hide it in
    combat and refuse ("blocked from an action only available to the Blizzard UI"). Put a **stand-in** frame in the
    list instead: an empty frame shown with the window and hidden with it, whose `OnHide` hides the window when
    `InCombatLockdown()` is false and shows itself again when it is true (so the next Escape after the fight still
    works). Item Sniper's Disenchant window (`EnchantQueue.lua`, 1.170.0) is the worked example [sim].
  - **Give every named frame a global name of its own.** A second `CreateFrame` with the same name takes over the
    global, so Escape (which looks windows up by name) hides whatever frame took the name last. In Crafting Buddy
    0.45.0 a new window named `CraftingBuddyStation` shared the name of the main window's Station filter button.
    Escape then hid the button for good, and the owner saw the filter vanish [game, Crafting Buddy 0.45.0]. The test:
    the fake client's `CreateFrame` notes a name that is already taken, and the suite fails on any.
  - The test: every top-level window of the addon is named in `UISpecialFrames` (or has a stand-in), and one
    simulated Escape leaves none shown (`tests/windows_tests.lua` in Item Sniper, "Escape closes every window").
- **Tooltips:** `GameTooltip:SetOwner(self, "ANCHOR_TOP")`, `:SetText(title, 1, 1, 1, 1, true)` (true = wrap),
  `:AddLine(text, r, g, b, true)`, `:Show()`, and `GameTooltip:Hide()` in `OnLeave`.
- **Rotated text:** `FontString:SetRotation(math.pi / 2)` works, but a rotated string that wraps itself cannot be
  centred; lay out one rotated line per `FontString` instead. See `research/ROTATED-TEXT.md` [game, 1.60.1].
- **Long one-line text:** `fs:SetWordWrap(false)` cuts it at the frame's edge. Put the whole text in a tooltip on
  a mouse-enabled frame over it.
- **Draggable, minimizable windows** (every window, the owner's rule):
  - Drag: `f:SetMovable(true)`, `f:EnableMouse(true)`, `f:SetClampedToScreen(true)`, and on the title bar
    `RegisterForDrag("LeftButton")` with `OnDragStart` calling `f:StartMoving()` and `OnDragStop` calling
    `f:StopMovingOrSizing()`, then saving `f:GetPoint()` in the saved variables and restoring it on load.
  - Minimize: a title-bar button 4 px left of the cog (`research/OPTIONS-MENUS.md`) that hides the body, sets the
    frame's height to the title bar's and flips to a restore glyph; a second click brings the body back. Save the
    state per window. Item Sniper's `Windows.lua` (section 16) collapses its windows this way.
  - **Minimize all** (S16): the main window's title bar gets a second button, 20 px left of its own minimize
    button, tinted gold (`GetNormalTexture():SetVertexColor(1, 0.82, 0)`) so the two are told apart. Keep a list of
    every window given a minimize button; the click collapses each one that is shown and not yet collapsed, through
    the same per-window function, so each is saved as collapsed like a hand click. When every shown window is
    collapsed the button shows the + art and the click expands them all; refresh its look whenever any window
    collapses or expands, and on the same tick that watches windows opening by themselves. Closed windows are left
    alone. Item Sniper 1.168.0, `Windows.lua` "Minimize all" [sim: not yet seen in game].
  - **Close all** (S29): a third title-bar button, 20 px left of Minimize all: the game's X art
    (`Interface\Buttons\UI-Panel-MinimizeButton-Up`, `-Down`, `-Highlight`) tinted the same gold. The click hides
    every shown frame of the addon that `UISpecialFrames` names, stand-ins included, so it does what Escape does and
    a window with a secure button waits for the end of a fight. Do not build a second list of windows for it. Keep the
    button on the folded title bar. Item Sniper 1.184.0, `Windows.lua` `Win.closeEverything` [sim: not yet seen in game].
  - **A second click closes** (S30): wire an open button to the window's toggle, never to its show function. Where one
    window serves several buttons, remember what it was opened for and close it only when the same button is clicked
    again. The test that keeps it true clicks every button of the addon twice in the fake client and fails when a
    window the first click opened is still shown: `tests/toggle_tests.lua` in item_sniper; it runs last, since it
    leaves the client in any state.
  - **A window never runs off the screen; a long list scrolls** (S17). [game, Crafting Buddy 0.33.0, 2026-12-17:
    its settings window grew with every new option until the last section fell off the bottom of the screen.] Put
    a list that grows (settings, rows) in a `ScrollFrame` with `UIPanelScrollFrameTemplate` and a content frame
    as its scroll child (`sf:SetScrollChild(content)`); size the content to the list, and the window to
    `min(list height + chrome, UIParent:GetHeight() * 0.85)`. Recompute on show. Do the same for the canvas page
    under Options > AddOns. Mind the tests: controls built into the content frame are no longer the window's
    direct children. Worked example: crafting_buddy `UI.Scroll` / `UI.MaxHeight` and `Options.lua` (0.33.1)
    [the fix: sim, not yet seen in game].
  - **Never minimize by clipping (`SetClipsChildren`).** [game, Item Sniper 1.106.0 and again Crafting Buddy 0.12.6]
    Turning `f:SetClipsChildren(true)` on to fold a window and off to restore it can leave the window clipped to
    a strip where the title bar was: restored, it shows only a sliver until it is closed and opened again (or
    stays so). Instead hide every child and region except the title bar's (title, X, cog, the minimize button,
    the solid fill), and on restore show them again and run the window's redraw so rows it does not need are
    hidden again.
  - **A folded window must not blink.** [game, Crafting Buddy 0.12.7 to 0.22.0, 2026-12-17] A sweep alone (an
    `OnUpdate` every 0.1 s that hides what the window's code shows meanwhile) is not enough: every redraw (after
    each craft, on a 1-2 s timer at the auction house) calls `Show` on rows and texts, and they flash in until the
    next sweep. While folded, also replace `Show` on each hidden child and region with a do-nothing function
    (`obj.Show = NOSHOW`, an instance field over the widget's method), and on restore remove it (`obj.Show = nil`)
    before showing them again. Keep the sweep for children created while folded. [the blink: game; the fix:
    sim, not yet seen in game] Worked example: `UI.Minimize` in crafting_buddy `UI.lua`; Item Sniper
    `Windows.lua` (Hold/Release) does the same more thoroughly.
  - **Stacking: the window in front hides the ones behind it.** Seen in game (Crafting Buddy 0.11.0, 2026-12-17):
    several windows in the same strata at the same frame level drew their rows into each other, and a
    semi-transparent backdrop (`UI-DialogBox-Background-Dark` at alpha 0.92) let the text behind show through. The
    fix [game screenshot of the fault; the fix not yet seen in game, unverified]:
    `f:SetToplevel(true)` (raised when clicked), `f:Raise()` in `OnShow`, `OnMouseDown` and `OnDragStart`, a
    frame level of its own for each window when it is made (e.g. `10 + index * 40`), and a solid fill under
    everything: a `BACKGROUND` texture at sublevel -8 with `SetColorTexture(0.05, 0.05, 0.06, 1)`, inset 3 px inside
    the border. Prevention: build every window through one helper that does all of this, and let windows add
    their own `OnShow` work through the helper (Crafting Buddy's `UI.OnShow(win, fn)`), because a later
    `SetScript("OnShow")` replaces the handler and drops the raise (`HookScript` set before it is lost the same
    way). Worked example: [`UI.lua`](https://github.com/usshadowop/crafting_buddy/blob/main/CraftingBuddy/UI.lua).
- **Minimap button** (every addon has one, with a "Show minimap button" option; the layout LibDBIcon and every
  other button uses):
  - A 31x31 button, strata `MEDIUM`, level 8.
  - Background `Interface\Minimap\UI-Minimap-Background` 24x24, centred.
  - Icon 18x18, centred, with `SetTexCoord(0.05, 0.95, 0.05, 0.95)` to trim its square edge.
  - Ring `Interface\Minimap\MiniMap-TrackingBorder` 50x50, anchored `TOPLEFT` to the button's `TOPLEFT`.
  - Highlight `Interface\Minimap\UI-Minimap-ZoomButton-Highlight`.
  - Place it by an angle around the minimap and save the angle.
- **Sounds:** `pcall(PlaySound, SOUNDKIT.RAID_WARNING, "Master")`. Others: `PVP_THROUGH_QUEUE` (8459, the
  battleground "ready" sound) [source], `ALARM_CLOCK_WARNING_3`,
  `LOOT_WINDOW_COIN_SOUND`. **Never use `SOUNDKIT.TELL_MESSAGE`** (the whisper "pst"): it makes the player think
  a whisper came in.
- **Flash the taskbar icon:** `(C_Client and C_Client.FlashClientIcon or FlashClientIcon)()`.
- **A shift-clicked item into your own edit box:** the game's modified-click handler ends in
  `ChatFrameUtil.InsertLink(link)` (`Blizzard_ChatFrameBase/Shared/ChatFrameUtil.lua`) [source]; the old global
  `ChatEdit_InsertLink` is only in the deprecation fallbacks. `hooksecurefunc(ChatFrameUtil, "InsertLink", fn)` and
  take the link when your box `HasFocus()` [unverified in game; worked example `SnipeLite/SnipeLite.lua`, the Add
  row]. A dropped item: `GetCursorInfo()` gives `"item", itemID, link` in the box's `OnReceiveDrag` and
  `OnMouseDown`, then `ClearCursor()`.
- **Money text:** amounts are in copper (1g = 10000). `GetMoneyString(copper)` gives the game's own coin text.
- **Repaint on a timer, not inside hot events.** Update windows a few times a second from `OnUpdate` or
  `C_Timer`, never from inside a search answer handler.

## 12. TradeSkillMaster prices

- Call `TSM_API.GetCustomPriceValue(source, "i:" .. itemID)`. It returns copper, or nil and a reason. Check that
  `TSM_API` exists, because TSM may not be loaded. Sources include `DBMarket`, `DBRegionSaleAvg`,
  `DBRegionSaleRate`, `DBRegionSoldPerDay`, `DBMinBuyout`, and the string can be an expression (`DBMarket*0.8`).
- **[game]** TSM rounds every value to a whole number, as it does copper. A sale rate of 0.94 comes back as 1, or
  as "no value" under 0.5. To get fractions, ask for `source .. "*1000"` and divide by 1000.
- **[game, seen 2026-12-30]** TSM adds its price lines to another addon's tooltip too: `GameTooltip:SetHyperlink("item:" .. itemID)`
  is enough.
- **[game, saved file read 2026-12-23]** TSM's Accounting keeps its own record of money and item movements, whatever
  other addons are paused or closed, and a chat can read it out of game from
  `WTF\Account\<account>\SavedVariables\TradeSkillMaster.lua`. Keys `r@<realm>@internalData@csvSales`, `csvBuys`
  (columns `itemString,stackSize,quantity,price,otherPlayer,player,time,source`; price is per unit in copper; source
  is `Auction`, `Vendor` or `Trade`), `csvExpired` and `csvCancelled` (`itemString,stackSize,quantity,player,time`),
  `csvIncome` and `csvExpense` (`type,amount,otherPlayer,player,time`; postage, repair bills, money transfers). Each
  value is one string with `\n` between rows. It does not record crafts, disenchants, loot or bank moves. Use it to
  check another addon's ledger before building a new recorder.
- **[game, saved files read 2026-12-25] Do not trust the `quantity` column of those TSM rows on Forever: it runs about
  double.** Snipe Lite's own win log had 623 Runecloth bought in one stretch where `csvBuys` said 1,227 (its
  `stackSize` column added up to 623). Sales that another addon read once from the mailbox show 1 to 8 times over.
  Adding up `stackSize` is not exact either: it came to 1,871 where 2,513 were bought, since a row can stand for
  several mails. The mechanism [source, TSM's `LibTSMService/Source/Ledger/Mail.lua` and `Transactions.lua`]: it
  writes the row when `TakeInboxMoney`, `TakeInboxItem` or `AutoLootMailItem` is called, before the mail leaves the
  inbox, never checks whether that mail was counted already, and adds a second row with the same item, price, seller and
  stack size to the first one's `quantity`. So every repeated take of one mail counts it again; what repeats it (most
  likely a mail opener's retry) is [unverified]. Never use `quantity` to set another ledger right. In `csvSales`, one
  row per distinct sale (its `stackSize` units at its `price`, `quantity` ignored) matched the units bought or crafted
  for most items over a month, and its `time` is when the item sold, not when the mail was taken [files compared
  2026-12-26]. It can still be short where two mails share one row, so check it against the character's own gold
  changes (Gold Journal): 80 mails decoded that way were right to the copper.
- **TSM and price websites show the same hourly auction data [files and site read 2026-12-23, 8 items, one market].**
  MetaForge (`metaforge.app/api/wow-forever/auctions/us-pvp-horde/items/<id>`, copper, no key) and TSM's app file
  (`TradeSkillMaster_AppHelper\AppData.lua`, `minBuyout` and `numAuctions`) agreed to the copper and to the auction
  for the same hour's snapshot. Compare the same market and the same hour, or they look different. Its "market
  price" sits near TSM's `marketValueRecent` (0 to 7% under), not `marketValue`, which moves slower. The shared source is most likely
  Blizzard's web API; MetaForge does not say so [unverified]. A community post
  (`us.forums.blizzard.com/en/blizzard/t/60334`) lists that API's Forever auction routes. The addon's live scan is
  fresher than either.
- **All three houses of a realm can be compared from MetaForge's listing pages [site read 2026-12-30].**
  `metaforge.app/api/wow-forever/auctions/<market>?page=N` returns 50 items a page with `min`, `market`, `median`,
  `units`, `listings` and `vendorBuy`; markets `us-pvp-alliance`, `us-pvp-horde`, `us-pvp-neutral` (7,512, 7,435 and
  4,093 items). One snapshot, US PvP: the two faction houses are at parity overall (median Alliance/Horde ratio 0.96
  to 1.07 in every category), and the neutral lowest price is above both houses on 76% of items listed in all three,
  below both on 5%. Asking prices only, no sales.
- **Item sources on Forever are not vanilla's [Wowhead Forever, one item, 2026-12-30].** Pattern: Black Whelp Cloak
  (7289) drops from Redridge Mongrels and has no vendor. Check a source on `wowhead.com/forever/item=<id>` before
  reasoning from where an item came from in vanilla. Wowhead refuses bulk lookups (HTTP 405 after about 100 item
  pages, three at a time): look up a handful, do not crawl. Item tables for names and classes: `wago.tools/db2/<Table>/csv?build=<version>`,
  product `wowf` in `wago.tools/api/builds` (ItemSparse there is partial; Item is whole).
- `AppData.lua` numbers are base 32 (digits 0-9, A-V): `11D` is 1069 copper.
- **[source and files read 2027-01-01] TSM 4.15.16 no longer reads `TradeSkillMaster_AppHelper\AppData.lua`.** It loads
  its own `TradeSkillMaster\AppData.lua` (through `ADDON_TABLE.LoadAppData`), and nothing in it defines
  `TSM_APPHELPER_LOAD_DATA`, which the old helper calls, so the helper's data is dropped without an error. Until the TSM
  desktop app writes the new file, every AuctionDB source (`DBMarket`, `DBMinBuyout`, `DBRegion...`) has no value while
  `TSM_API` itself still works. Seen with the new file a 47-byte stub and the app still writing the old one. Check:
  the size of both files; `TSM_API.GetAuctionDBUpdateTimes()` returns nil, nil when no data is loaded. A script that
  reads TSM's prices out of game should take the newer of the two files.
- **Blizzard's web API for Forever auctions [community posts and one project's code, read 2026-12-23; no call made
  with credentials, unverified].** Token: POST `oauth.battle.net/token`, client ID and secret as Basic auth,
  `grant_type=client_credentials`, about 24 hours. Data: `us.api.blizzard.com`, `namespace=dynamic-forever-us`,
  `/data/wow/ruleset/{id}/auctions/` (house list, trailing slash required, `Last-Modified` is the snapshot time),
  `.../auctions/{houseId}` and `.../auctions/{houseId}/commodities`. Rulesets 1 PvP, 2 Normal, 3 Roleplay, 15
  Roleplay PvP; the ruleset does not filter, all 15 houses (110-121, 123-125) come back under each. Sorted by ID
  inside a faction the order is PvP, Normal, Hardcore, Roleplay, Roleplay PvP, so US PvP Horde should be 113 and its
  neutral house 116 (inferred). Checked 2026-12-24 with credentials, through the owner's recorder
  (`usshadowop/AH_data`): the routes work, and the house it records as Horde matched MetaForge `us-pvp-horde` on 10
  of 10 busy commodities, lowest price and units to the copper, same hour (the house ID itself is in the recorder's
  config, not read here). A snapshot about hourly; the first real one had 241,087 Horde auctions (14.7 MB items +
  8.7 MB commodities) and 27,146 neutral (2.5 MB), far above the 50,000 to 68,000 first read. The house list's
  `Last-Modified` is a few seconds before each house file's own. 36,000 requests an hour per client. The item endpoint returns 404 for about
  4 in 10 auctioned items. An addon cannot reach any of it: a website records it and serves a Lua file to download.

## 13. Performance

- Client-side work is negligible next to the server's throttle (well under 4% of a cycle). Evaluate each server
  answer once, cache it, and keep the client in the foreground at a high frame rate.
- Do the work for a decision **before** the press, so the press only makes the call.
- Spread big loops over frames, because of the per-addon execution limit.
- Anything that adds requests slows everything else that shares the gate (section 5). Measure before and after
  (section 15, the benchmark).

## 14. Lua 5.1 traps that bit

- No `goto`: use `if` blocks or a `repeat ... until true` with `break`.
- `ipairs` stops at the first nil: `ipairs({ nil, fallback })` never sees `fallback`. Use `for k = 1, 2`.
- In patterns `%` escapes: the format `"%%s"` is the text `%s`. Escape twice when building a pattern from a
  format string.
- `#t` on a table with holes is unreliable. Keep counts yourself.
- `select("#", ...)` counts varargs including trailing nils.
- A `local function` must be defined above its first use in the file (or forward-declared with `local f`).

## 15. Testing without the game: the fake client

Item Sniper is tested with a fake WoW client written in Lua. The addon's own files run unchanged on it, under Lua 5.1
like the game, on any machine: about 2,700 checks in 20 seconds. Game time is simulated, so ten minutes at the auction
house take a second or two. Copy it for a new addon.

| File | What it is |
|---|---|
| [`tests/wow_stub.lua`](https://github.com/usshadowop/item_sniper/blob/main/tests/wow_stub.lua) | **The fake client.** `GetTime` and `time` driven by the test; frames, events and `OnUpdate` scripts; tooltips, buttons, check boxes, edit boxes, font strings; slash commands, key bindings, sounds (it counts any use of the whisper sound); items (`W.items`), bags, a vendor, the mailbox with invoices (a test fakes the bank itself, as `bank_tests.lua` does); and a throttled auction house: batch and detailed searches, commodity quotes and purchases, `PlaceBid`, posting, your auctions, cancelling. **The hardware-event rule:** `W.press(fn)` runs `fn` as a key press, and a restricted call made outside one is logged in `W.violations`. Switches model what the traces showed: `ah.real` (the server's timing: quotes, the purchase request waiting for the gate), `ah.budget` (the request budget), `ah.pageSize` (listings handed out in parts), `ah.cancelNoEvent` (a cancel with no `AUCTION_CANCELED`), and more, each described where it is defined. |
| [`tests/run.py`](https://github.com/usshadowop/item_sniper/blob/main/tests/run.py) | **Runs the tests:** `python3 tests/run.py`. Uses `lua5.1` if it is on the PATH, else the `lupa` Python package (`pip install lupa`). It also fails when the addon changed without a higher version, or the changelog and speed table do not match it. |
| [`tests/run_tests.lua`](https://github.com/usshadowop/item_sniper/blob/main/tests/run_tests.lua) | **The runner:** loads the addon the way the game does (every file the `.toc` lists, in order, each given the addon's name and namespace), fires `ADDON_LOADED` and `PLAYER_LOGIN`, then runs one test file per feature. `check(condition, text)` prints `ok` or `FAIL`. |
| [`tests/autocancel_tests.lua`](https://github.com/usshadowop/item_sniper/blob/main/tests/autocancel_tests.lua) | **A test file to copy from** (auto cancel, 1.133.0): a whole session at the auction house (posting, the listings, ten minutes of checks, a press that cancels), then each rule on its own. [`tests/auctions_tests.lua`](https://github.com/usshadowop/item_sniper/blob/main/tests/auctions_tests.lua) is a longer one (My auctions and cancelling). |
| [`tests/bench.lua`](https://github.com/usshadowop/item_sniper/blob/main/tests/bench.lua), [`tests/bench.py`](https://github.com/usshadowop/item_sniper/blob/main/tests/bench.py) | **The benchmark:** the same sniping session on any build, with the game's server timing (five minutes warm, ten measured, a wheel tick every 50 ms, a cheap lot every 10 s): `python3 tests/bench.py <addon folder> <scenario>`. One line of figures: requests a second, how fast each lot is sniped, lots missed, CPU and memory. |
| [`tests/speed.py`](https://github.com/usshadowop/item_sniper/blob/main/tests/speed.py) | **Speed against the last release:** benches this checkout and the previous release on the same machine in every scenario, says whether this build is slower anywhere, and writes its row into [`docs/SPEED.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/SPEED.md). |

A test, in short:

```lua
local W = WOWSTUB                                    -- the fake client (wow_stub.lua also returns it)
W.fire("AUCTION_HOUSE_SHOW")
W.ah.listings[2589] = { { unitPrice = 950, quantity = 300 }, { unitPrice = 1000, quantity = 20, own = true } }
W.run(10)                                            -- ten seconds of game time: timers, OnUpdate, answers
W.press(function() MyAddon_ActionPressed() end)      -- a key press: restricted calls are allowed inside it
check(#W.violations == 0, "no restricted call outside a press")
check(#W.ah.cancels == 1, "the press cancelled one auction")
```

To use it for another addon:

- Copy `wow_stub.lua` and `run.py`, and write a `run_tests.lua` that loads your `.toc` (the first 20 lines of Item
  Sniper's do it) and then your test files.
- The stub has what Item Sniper calls. A function your addon calls that it lacks shows up as "attempt to call a nil
  value": add it to the stub, as close to the game as you know it, with a comment on where that knowledge came from.
- Its item table (`W.items`) holds Item Sniper's test items; add your own.
- **The fake client is only what we believe the game does.** When the game disagrees, the game wins: fix the stub to
  match, and mark facts that only the stub has shown **[sim]** (section 5 has one).

## 16. Item Sniper's files as worked examples

| For | Read |
|---|---|
| The core: saved settings and defaults, events, the slash command, the scan and the press that buys | [`ItemSniper/ItemSniper.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/ItemSniper.lua) |
| Your auctions, who is ahead in line, cancelling (overlapping cancels, settling them by the list) | [`ItemSniper/Auctions.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/Auctions.lua) |
| Posting, and background readers sharing the gate | [`ItemSniper/AutoPost.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/AutoPost.lua), [`ItemSniper/AutoCancel.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/AutoCancel.lua) |
| What sold, from the listings shrinking between readings | [`ItemSniper/QuickSell.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/QuickSell.lua) |
| The mailbox: counting sales and returns when they arrive | [`ItemSniper/Record.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/Record.lua) |
| Chat lines, filters, a tab of the addon's own | [`ItemSniper/ChatTab.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/ChatTab.lua) |
| Which auction house you are at; the bank | [`ItemSniper/House.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/House.lua), [`ItemSniper/Bank.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/Bank.lua) |
| Selling to a vendor | [`ItemSniper/VendorSell.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/VendorSell.lua) |
| A minimap button; a menu of every window (raising, collapsing) | [`ItemSniper/Minimap.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/Minimap.lua), [`ItemSniper/Windows.lua`](https://github.com/usshadowop/item_sniper/blob/main/ItemSniper/Windows.lua) |
| A map of all of it | [`docs/CODE-OVERVIEW.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/CODE-OVERVIEW.md) |

## 17. Way of working that paid off

- **Tests and a benchmark against the fake client** (section 15) before every push.
- **A trace option** that writes one line per request, answer and decision into a per-character saved table.
  Most of the **[game]** facts above came from traces the player sent back.
- **Versions.** Raise `## Version:` (MAJOR.MINOR.PATCH) on every change to the addon, add a `CHANGELOG.md` entry
  in plain words (what changed, what to watch for, what was not tested in game, whether saved settings changed),
  and start the commit subject with the version. The tests can fail when the addon changed without a higher
  version.
- **Downloads for rollback:** `git archive --format=zip -o Addon.zip HEAD Addon CHANGELOG.md`. A changelog
  entry's "Build" line links the zip of its commit
  (`https://github.com/<owner>/<repo>/archive/<hash>.zip`).
- **Working with Claude chats** (`templates/CLAUDE-TEMPLATE.md` in this repository is the file to copy; Item Sniper's [`CLAUDE.md`](https://github.com/usshadowop/item_sniper/blob/main/CLAUDE.md) is it filled in):
  - A `CLAUDE.md` at the top of the repository with the owner's rules (the ten at the top of this file, versions,
    tests, speed) that sends every chat to this repository first. Every chat reads it by itself.
  - A map of the code ([`docs/CODE-OVERVIEW.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/CODE-OVERVIEW.md)), where the last chat left off
    ([`docs/HANDOFF.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/HANDOFF.md)), and ideas kept for later ([`docs/LATER.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/LATER.md)).
  - Several chats at once, each on its own branch: each brings its branch up to the newest `main` before it reads
    code, and fast-forwards `main` after each commit, so `main` always has every finished change.
  - These sessions may not push git tags (HTTP 403), so a changelog entry's Build line names the commit instead.
  - Speed is tracked per release: every release has a row in [`docs/SPEED.md`](https://github.com/usshadowop/item_sniper/blob/main/docs/SPEED.md) from `tests/speed.py`.
- **Install for the player:** delete the old folder, copy the new one into `Interface\AddOns`, then `/reload`
  (enough for a new addon or a new file too: section 1).
  Saved settings live in `WTF\Account\<account>\SavedVariables\<Addon>.lua`, not in the addon folder.
- **Things only a live server can settle** (Item Sniper's open questions; worth a small in-game test before
  building on them):
  - Whether a post or a purchase consumes a scan slot.
  - Whether a message sent while the gate is closed is queued or dropped.
  - Whether several `PlaceBid` calls in one press all go through.
  - Whether a held gamepad stick counts as a continuous hardware event.
  - Whether a cancel sent before the game has confirmed the one before always goes through (Item Sniper assumes so
    from 1.132.0; **[sim]** only).
