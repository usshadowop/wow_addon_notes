# Addon map: what each addon is, what it touches, and what to read

**Start here, in every chat, before opening any repository.** One page instead of six repositories: which addon
owns a feature, where two addons depend on each other, and the smallest set of files to read for the job in hand.
Versions, saved tables, commands, file and document sizes are in `ADDON-FACTS.md`, written by `tools/addon_map.py`
from the checkouts: `grep` it, do not read it. This page is kept by hand ("Keeping this page true", at the end). Last checked by hand: 2026-12-23.

## 1. The addons

| Addon (command) | Repository, folder | What it does | Sends to the auction house | Its own map |
|---|---|---|---|---|
| **Item Sniper** (`/snipe`) | `item_sniper`, `ItemSniper/` | Watches items and buys on a key press; flips, selling and posting, auto cancel, the mailbox, the Enchant (disenchant) feature, arbitrage and discovery. The big one: 2 MB of Lua. | yes: scans, buys, posts, cancels | `docs/CODE-OVERVIEW.md` |
| **Snipe Lite** (`/sl`) | `item_sniper`, `SnipeLite/` | Pure sniping of commodities at a set price; scan or quote-first. Own version. | yes: scans, buys | `SnipeLite/README.md` |
| **AH Scanner** (`/ahs`) | `item_sniper`, `AHScanner/` | Records what the auction house shows (wide and deep scans) for study. Buys nothing. Own version. | yes: reads only | `AHScanner/README.md` |
| **Gold Journal** (`/gj`) | `item_sniper`, `GoldJournal/` | Always-on record of gold and bag changes; `/gj tsm` compares TSM, Crafting Buddy and Item Sniper records. | no | the head of `GoldJournal.lua` |
| **Crafting Buddy** (`/cb`) | `crafting_buddy`, `CraftingBuddy/` | Recipes, what they cost and earn, a shopping order bought a press at a time, a crafting window, the cost ledger, posting and cancelling crafted goods. | yes: reads, buys, posts, cancels | `docs/CODE-OVERVIEW.md`; the plan is `docs/FOUNDATION.md` |
| **AH Cold Call** (`/coldcall`) | `AH_cold_call`, `AHColdCall/` | Lists an item's sellers, then prefills a "sell it to me COD" mail to each. Never sends a mail itself. | yes: reads only | `docs/CODE-OVERVIEW.md` |
| **Ench Seller Helper** (`/esh`) | `ench_seller_helper`, `EnchSellerHelper/` | Lists the player's enchants and announces them by click (say, yell, Trade, whisper), with a never-twice check. The Restock window (0.74.0) buys enchanting materials a press at a time. | yes: one price lookup call; reads and buys while the Restock window is open | `docs/CODE-OVERVIEW.md` |
| **Cheap Crates** (`/crates`) | `cheap_crates`, `CheapCrates/` | Prices Waylaid Crates and their fill bundles, ranks by cost per Merchant's Favor, buys the cheapest set a press at a time; fill or sell for crates you own; crafts bundles bought as base materials. | yes: reads, buys | `docs/CODE-OVERVIEW.md` |
| **Recipe Deals** (`/rd`) | `wow_addon`, `addons/RecipeDeals/RecipeDeals/` | Searches for the recipes of the ticked professions and lists those close to their lowest recorded price, to buy and learn. Buys nothing. | yes: reads only, on a click | its `CLAUDE.md`; the rule is `docs/FORMULA.md` |
| **AH Suite** (`/ahsuite`) | `wow_addon`, `addons/AHSuite/AHSuite/` | One page under Options > AddOns: every addon above, live or paused, with its Pause / Resume button. Owns no switch of its own. | no | its `CLAUDE.md` |

Not an addon with code, and not in these repositories: **AH Web Data** (`AHWebData/`, global table `AHWebData`), a
data-only folder written every 15 minutes by the PC script in `usshadowop/AH_data`, `pc/` (AH Feed; its `README.md`
has the 16 columns and the SQLite history at `C:\AHFeed`). Running since 2026-12-24, both houses hourly; since 0.5.0 a second file, `AHWebHistory.lua` (global `AHWebHistory`), has the hourly prices of Crafting Buddy's items; Item Sniper reads its two arbitrage lists (section 3).

Small and one-off addons live together in `usshadowop/wow_addon`, one folder each under `addons/` (S32); its `README.md`
lists them. Most are not in the table above: one gets its row here when it moves to a repository of its own, or
sooner if it sends to the auction house or uses another addon's names.

Not in these repositories: TradeSkillMaster (third party; prices through `TSM_API`, its accounting in
`TradeSkillMasterDB`; quick start section 12).

## 2. Which addon owns a feature

Open only the owner's repository unless section 3 names a link.

| The job | Owner | Start in |
|---|---|---|
| Sniping speed, the scan, the request budget, the buy key | Item Sniper | `ItemSniper.lua` (`ItemSniper.Budget`, the scan), `tests/speed.py`; `research/AUCTION-HOUSE-SPEED.md` first |
| A stripped test of a buying idea before it goes into Item Sniper | Snipe Lite | `SnipeLite/SnipeLite.lua` |
| Flips, flip stock, lots and what a unit cost | Item Sniper | `Flip.lua`, `Other.lua` |
| Selling, vendor-or-auction rule, posting, undercutting, cancelling (bought goods; crafted goods too since 1.191.0, by Crafting Buddy's rule) | Item Sniper | `Sell.lua`, `QuickSell.lua`, `AutoPost.lua`, `AutoCancel.lua`, `Auctions.lua` |
| Disenchant deals | Item Sniper | the `Enchant*.lua` files |
| Mailbox, bank, bag check | Item Sniper | `Record.lua` (the mailbox), `Bank.lua`, `BagCheck.lua` |
| Recipes, reagent prices, the shopping order, crafting, cost of crafted goods, posting crafted goods | Crafting Buddy | `Recipes.lua`, `Prices.lua`, `Order.lua`, `Crafter.lua`, `CraftOrder.lua`, `Ledger.lua`, `Post.lua` |
| The old Crafting window inside Item Sniper (`Craft.lua`) | Item Sniper, switched off by default since 1.165.0; Crafting Buddy replaced it | do not build on it |
| Market recording and study data | AH Scanner | `AHScanner.lua` |
| Gold and item movement records, comparing ledgers | Gold Journal | `GoldJournal.lua` |
| Asking sellers by mail | AH Cold Call | `Scan.lua`, `MailPanel.lua` |
| Selling enchants in chat, buyer tracking, whispers, invites | Ench Seller Helper | `Whisper.lua`, `Window.lua` |
| Restocking enchanting materials (casts wanted, the shortfall, one-press buying under a most) | Ench Seller Helper | `Restock.lua` (modelled on Crafting Buddy's `Order.lua`) |
| Recipes to learn that are cheap now, by profession | Recipe Deals | `Price.lua`, `Scan.lua` |
| Waylaid Crates and Merchant's Favor | Cheap Crates | `Scan.lua`, `Buy.lua`, `Owned.lua`, `Craft.lua` |
| One page that pauses and resumes every addon; a new auction house addon gets a row in its `A.ADDONS` | AH Suite | `AHSuite.lua` |
| A rule for every addon (Pause, layouts, options, log window) | `STANDARDS.md` here | the research file the entry names |

## 3. Where one addon depends on another

These are all of them (`tools/addon_map.py --check` fails when one side is renamed). Every one is optional at run
time: the caller checks the other addon is loaded and has the function. Changing either side of a row means
opening the other side too; nothing else crosses a repository line.

| Who asks | What it uses | Owned by | Why |
|---|---|---|---|
| Crafting Buddy `Gate.lua` | `ItemSniper.IsScanning()` | Item Sniper `ItemSniper.lua` | Crafting Buddy stands back while the sniper scans |
| Ench Seller Helper `Restock.lua` (0.74.0) | `ItemSniper.IsScanning()` | Item Sniper `ItemSniper.lua` | the Restock window reads and buys nothing while the sniper scans |
| Crafting Buddy `Prices.lua`, `Reader.lua` | `ItemSniper.Lowest(itemID)` returns price, age | Item Sniper `ItemSniper.lua` (`Flip.lowest`) | reuse a fresh reading instead of a second request |
| Crafting Buddy `Recipes.lua` (`/cb import`) | saved table `ItemSniperDB.craft.chars` | Item Sniper `Craft.lua` | one-time copy of recipes read by the old Crafting window |
| Item Sniper `Other.lua`, `Sell.lua` (`craftWarn`), `Craft.lua` | `CraftingBuddy.GetCost(itemID)`, `CraftingBuddy.IsCraftedGood(itemID)` | Crafting Buddy `Ledger.lua` | cost of a crafted unit for profit and the sell warning |
| Item Sniper `Leftovers.lua` (its window, and auto post for the taken items) | `CraftingBuddy.Leftovers()`; an older Crafting Buddy: `CraftingBuddyDB.ledger.lots` | Crafting Buddy `Leftovers.lua` (0.68.0; the row's fields are at its top; 0.80.0: units up and in the mail too) | what a crafting session left to sell, less what the queue keeps; the taken items keep their tick while units are up |
| Item Sniper `VendorSell.lua` (1.199.0) | `CraftingBuddy.VendorGoods()` | Crafting Buddy `Leftovers.lua` (0.95.0; kept in `CraftingBuddyDB.vendorGoods`) | crafted goods a vendor pays as well for, on the Sell to vendor window (the Sniper Vendor button at a vendor) |
| Crafting Buddy `Leftovers.lua` | `ItemSniper.ShowLeftovers()`, `ItemSniper.Leftovers.isShown`, `.hide` | Item Sniper `Leftovers.lua` (1.183.0) | the "Sell in Item Sniper" buttons and `/cb leftovers` |
| Item Sniper `AutoCancel.lua`, `Leftovers.lua` | `CraftingBuddy.CancelInfo(id)`, `.JudgeListings(id, rows, commodity)`, `.CraftPays(id)`, `.IsNewFloor(id, low)`, `.InProfitWindow(id, price)` (0.81.0, Aggressive mode) | Crafting Buddy `Cancel.lua` (0.72.0) | auto cancel and relisting of crafted goods by Crafting Buddy's rule |
| Crafting Buddy `Cancel.lua` | `ItemSniper.AutoCancel.coversCrafted()` | Item Sniper `AutoCancel.lua` (1.191.0) | Crafting Buddy cancels nothing while Item Sniper does |
| Item Sniper `Craft.lua` | `CraftingBuddy.Window.Toggle` | Crafting Buddy `Window.lua` | `/snipe craft` opens Crafting Buddy's window |
| Item Sniper `AHMode.lua` (the AH mode switch) | `CraftingBuddy.SetIdle(on, house)`, `.UserPaused()`, `.SetPaused`, `.Awake`, `.Window.Show` | Crafting Buddy `Core.lua` (0.71.0) | at the auction house the addon not chosen is idle |
| Crafting Buddy `Core.lua`, `Minimap.lua` | `ItemSniper.AHMode`: `.house`, `.apply`, `.set`, `.slash`, `.available`, `.get`, `.TEXT` | Item Sniper `AHMode.lua` (1.188.0) | the same switch from its side; the choice is saved in `ItemSniperDB.ahMode` |
| Item Sniper `ItemSniper.lua` (Pause section) | `SnipeLite_SetPaused`, `SnipeLiteDB.paused`, `AHScanner_SetPaused`, `AHScannerDB.paused` | Snipe Lite, AH Scanner | pause boxes for the small tools in Item Sniper's settings |
| Snipe Lite (`/sl pull`) | `ItemSniperDB.items` (`itemID`, `maxPrice`) | Item Sniper | fill its list from the watch list |
| Snipe Lite (each win) | `ItemSniper.Flip.wonElsewhere(itemID, qty, price, by)` | Item Sniper `Flip.lua` (1.192.0) | the win is a flip in Item Sniper's record, also while that addon is paused (Snipe Lite 0.23.0) |
| Item Sniper `WebLists.lua` (1.194.0) | `AHWebData.snapshot`, `AHWebData.arbitrage.faction` / `.neutral` (rows: item, most to pay, ...) | AH Feed 0.3.0, `AH_data` `pc/ahfeed/arbitrage.py` | two ranked arbitrage lists among the saved lists, filled again at login |
| Recipe Deals `Scan.lua` (0.1.0) | `ItemSniper.IsScanning()` | Item Sniper `ItemSniper.lua` | its search waits while the sniper scans |
| Crafting Buddy `WebHistory.lua` (0.89.0) | `AHWebHistory.markets.faction` / `.neutral`: `side`, `times`, `items[id]` ("lowest,units;...") | AH Feed 0.5.0, `AH_data` `pc/ahfeed/hourly.py` | the price history window's hours it did not read itself, and its Best hours view (`BestHours.lua`, `/cb hours`, 0.90.0) |
| AH Feed `hourly.py` (0.5.0) | Crafting Buddy's saved file: the item ids in `CraftingBuddyPricesDB` | Crafting Buddy `History.lua`, `Reader.lua` | which items get hourly prices |
| Recipe Deals `Price.lua` (0.5.0) | `AHWebData.snapshot`, `.historyHours`, `.items[id]` columns 1, 6, 7, 17 and 18 | AH Feed, `AH_data` `pc/ahfeed/output.py` | the usual and the lowest price of a recipe this week, and its trend |
| Recipe Deals `Profit.lua` (0.4.0) | `AHWebData.items[id]` columns 1, 4 and 6; `CraftingBuddyDB.vendorBuy[id].unit`; `TSM_API` | AH Feed, Crafting Buddy `Prices.lua`, TSM | what one craft of an unlearned recipe earns now, and the crafted item's sale rate |
| Recipe Deals `Favor.lua` (0.6.0) | `CheapCrates.ns.PlanFavor(favor, false)` returns a plan (`cost`, `short`), `CheapCrates.ns.db.lastScan` | Cheap Crates `Core.lua`, `Scan.lua` | what a recipe's Merchant's Favor price costs in gold |
| AH Scanner (list drop-downs) | `ItemSniperDB.items`, `ItemSniperDB.lists`, `SnipeLiteDB.list`, `SnipeLite_List` | Item Sniper, Snipe Lite | pick what to record |
| Gold Journal (`/gj tsm`) | `CraftingBuddyDB.ledger.lots`, `CraftingBuddy.CharKey`, `CraftingBuddy.Recipes.IsCraftedGood`, `ItemSniperDB.flip`, `ItemSniperDB.other` (lots: `qty`, `cost`), `TradeSkillMasterDB`, `TSM_API` | Crafting Buddy, Item Sniper, TSM | the reconcile test |
| Cheap Crates `Owned.lua` (the Sell tick on My crates) | `ItemSniper.AutoPost.pick(id, on, name, link)`, `.on()`, `ItemSniper.Flip.db().autoItems`, `ItemSniper.Sell.refresh()` | Item Sniper `AutoPost.lua`, `Flip.lua`, `Sell.lua` | put a crate you own on the sell list (Cheap Crates 0.12.0) |
| AH Suite `AHSuite.lua` (0.1.0) | the Pause of each: `ItemSniper.Pause.set` / `.idle` and `ItemSniperDB.paused`, `SnipeLite_SetPaused` / `_IsPaused`, `AHScanner_SetPaused` / `_IsPaused`, `CraftingBuddy.SetPaused` / `.UserPaused` / `.idle`, `CheapCrates.ns.SetPaused` / `.paused`, `RecipeDeals.SetPaused` / `.paused`, `EnchSellerHelper.setPaused` / `.paused`, `AHColdCall.SetPaused` / `.paused`, `GoldJournal_SetPaused` and `GoldJournal.Paused` | each addon | one page that shows and switches them all |

AH Cold Call touches no other addon of the owner's. Ench Seller Helper reads TSM prices and, since 0.74.0, asks Item
Sniper whether it is scanning (the row above).

Changing the shape of a saved table named above (`ItemSniperDB.items`, `.lists`, `.flip`, `.other`, `.craft`,
`CraftingBuddyDB.ledger.lots`, `SnipeLiteDB.list`) is a cross-addon change.

## 4. The one shared thing: the auction house throttle

Every addon's requests draw on the same server throttle (quick start section 5, `research/AUCTION-HOUSE-SPEED.md`),
and the owner's rule is that sniping never gets slower. How each one stands back today:

- **Item Sniper:** `ItemSniper.Budget` (its own request budget) and the throttle check; it is the one the others yield to.
- **The AH mode switch** (Item Sniper `AHMode.lua`): Sniper or Crafting chosen, the other of the two sends nothing at
  the auction house. On Both (the start value) they share it as below. Its bar is always on screen there (1.190.0).
- **Crafting Buddy:** `Gate.lua` `G.Busy()`: the throttle, `ItemSniper.IsScanning()`, and a watch on every sending
  call by anyone in the last 3 s. The fullest gate; the model for a new addon.
- **Ench Seller Helper (the Restock window, 0.74.0):** `Restock.busy()`: the throttle, `ItemSniper.IsScanning()`, its own
  AH mats scan, and for its own reads the mouse on the game's window. It sends only while its Restock window is open.
  The AH mode switch does not cover it.
- **Recipe Deals:** the throttle and `ItemSniper.IsScanning()`; two or three requests per click on Search, none otherwise.
- **Snipe Lite, AH Scanner, Cheap Crates (`ns.ThrottleReady()`), AH Cold Call:** only
  `C_AuctionHouse.IsThrottledMessageSystemReady()`. They do not know Item Sniper is scanning. Item Sniper can pause
  Snipe Lite and AH Scanner from its settings; nothing pauses the other two but their own Pause.

An addon that newly sends to the auction house gets a row in section 1 and a line here.

## 5. What to read for a job (and what not to)

The documents were written to be complete, not to be read whole every time. Sizes are in `ADDON-FACTS.md`.

1. This page. Then only the owner's repository (section 2). The rules common to every addon are in `CLAUDE.md` here, once (S27).
2. In that repository: `docs/HANDOFF.md` (kept short: the state and the open threads), then the part of
   `docs/CODE-OVERVIEW.md` for the files in hand. Find a file's row with `grep -n "FileName.lua" docs/CODE-OVERVIEW.md`
   rather than reading the page.
3. The quick start by section, not whole. `grep -n "^## " WOW-ADDON-QUICKSTART.md` gives the line of each section;
   read the ones the job touches:

   | The job touches | Quick start sections | Research file |
   |---|---|---|
   | auction house requests, buying, posting | 3, 5 | `research/AUCTION-HOUSE-SPEED.md` |
   | keys, the wheel, secure buttons | 3, 4 | |
   | mail, bank, bags, vendors | 6, 7, 8 | |
   | chat, whispers, /who | 3, 9 | `research/TARGET-AND-PING.md` |
   | windows, options, layouts, the log window | 11 | `research/OPTIONS-MENUS.md`, `WINDOW-LAYOUTS.md`, `ACTIVITY-LOG.md` |
   | Pause, asleep with windows closed | | `research/OFF-SWITCH.md` |
   | prices from TSM, TSM's accounting records | 12 | |
   | professions and recipes | | `research/PROFESSIONS.md` |
   | tests, the fake client | 15 | |
   | a new addon from nothing | all of it, once | `templates/CLAUDE-TEMPLATE.md` |

4. `STANDARDS.md`: only the rows after the repository's "Notes read up to" marker (`tail`).
5. Code: `grep -n` for the function, then read around it. Never read `ItemSniper.lua` (417 KB), `Sell.lua` or
   `Flip.lua` whole.
6. Never read a `CHANGELOG.md` whole (Item Sniper's is over 100,000 tokens). The newest entry is at the top:
   `head -40`. For the history of one thing, `grep -n`.
7. Item Sniper's `README.md` (the user guide, 108 KB) and `docs/SPEED.md` (a row per release) are for looking
   things up with `grep`, not for reading.
8. A question about one addon needs no other repository. Do not fetch, test or read the others "to be sure";
   section 3 says when a second one matters.

## 6. Traps

- `item_sniper` holds four addons. Only `ItemSniper/` follows Item Sniper's version, changelog and speed rules; the
  other three have their own versions.
- A fresh checkout may sit on an old `claude/...` branch (every default branch is `main` since 2026-12-23, but a
  chat can still start on its own branch). Always `git fetch origin main` and move to it before reading.
- Work can be waiting on another chat's branch, not yet on `main` (S24). The repository's `docs/HANDOFF.md` and the
  project's memory say what is waiting; `main` alone does not.
- The Drive folder (`G:\My Drive\Wow Add Ons`) can hold a newer build than `main` (AH Scanner did on 2026-12-22).

## Keeping this page true

- **When a change adds, removes or renames something another addon uses**, or adds an addon, a saved table, a slash
  command or a new kind of auction house request: fix sections 1 to 4 here in the same chat, add the link to
  `LINKS` in `tools/addon_map.py`, and run it with `--write`.
- **At the end of any chat that raised a version:** `python3 tools/addon_map.py --write` and commit (it takes a
  second and reads nothing into the chat).
- `python3 tools/addon_map.py --check` exits 1 when a link's pattern has gone from either side.
