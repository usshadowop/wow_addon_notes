# Addon map: what each addon is, what it touches, and what to read

**Start here, in every chat, before opening any repository.** One page instead of six repositories: which addon
owns a feature, where two addons depend on each other, and the smallest set of files to read for the job in hand.
The facts table at the bottom is written by `tools/addon_map.py` from the checkouts; the rest is kept by hand
("Keeping this page true", at the end). Last checked by hand: 2026-12-23.

## 1. The addons

| Addon (command) | Repository, folder | What it does | Sends to the auction house | Its own map |
|---|---|---|---|---|
| **Item Sniper** (`/snipe`) | `item_sniper`, `ItemSniper/` | Watches items and buys on a key press; flips, selling and posting, auto cancel, the mailbox, the Enchant (disenchant) feature, arbitrage and discovery. The big one: 2 MB of Lua. | yes: scans, buys, posts, cancels | `docs/CODE-OVERVIEW.md` |
| **Snipe Lite** (`/sl`) | `item_sniper`, `SnipeLite/` | Pure sniping of commodities at a set price; scan or quote-first. Own version. | yes: scans, buys | `SnipeLite/README.md` |
| **AH Scanner** (`/ahs`) | `item_sniper`, `AHScanner/` | Records what the auction house shows (wide and deep scans) for study. Buys nothing. Own version. | yes: reads only | `AHScanner/README.md` |
| **Gold Journal** (`/gj`) | `item_sniper`, `GoldJournal/` | Always-on record of gold and bag changes; `/gj tsm` compares TSM, Crafting Buddy and Item Sniper records. | no | the head of `GoldJournal.lua` |
| **Crafting Buddy** (`/cb`) | `crafting_buddy`, `CraftingBuddy/` | Recipes, what they cost and earn, a shopping order bought a press at a time, a crafting window, the cost ledger, posting and cancelling crafted goods. | yes: reads, buys, posts, cancels | `docs/CODE-OVERVIEW.md`; the plan is `docs/FOUNDATION.md` |
| **AH Cold Call** (`/coldcall`) | `AH_cold_call`, `AHColdCall/` | Lists an item's sellers, then prefills a "sell it to me COD" mail to each. Never sends a mail itself. | yes: reads only | `docs/CODE-OVERVIEW.md` |
| **Ench Seller Helper** (`/esh`) | `ench_seller_helper`, `EnchSellerHelper/` | Lists the player's enchants and announces them by click (say, yell, Trade, whisper), with a never-twice check. | one price lookup call | `docs/CODE-OVERVIEW.md` |
| **Cheap Crates** (`/crates`) | `cheap_crates`, `CheapCrates/` | Prices Waylaid Crates and their fill bundles, ranks by cost per Merchant's Favor, buys the cheapest set a press at a time. | yes: reads, buys | `docs/CODE-OVERVIEW.md` |

Not in these repositories: TradeSkillMaster (third party; prices through `TSM_API`, its accounting in
`TradeSkillMasterDB`; quick start section 12).

## 2. Which addon owns a feature

Open only the owner's repository unless section 3 names a link.

| The job | Owner | Start in |
|---|---|---|
| Sniping speed, the scan, the request budget, the buy key | Item Sniper | `ItemSniper.lua` (`ItemSniper.Budget`, the scan), `tests/speed.py`; `research/AUCTION-HOUSE-SPEED.md` first |
| A stripped test of a buying idea before it goes into Item Sniper | Snipe Lite | `SnipeLite/SnipeLite.lua` |
| Flips, flip stock, lots and what a unit cost | Item Sniper | `Flip.lua`, `Other.lua` |
| Selling, vendor-or-auction rule, posting, undercutting, cancelling (bought goods) | Item Sniper | `Sell.lua`, `QuickSell.lua`, `AutoPost.lua`, `AutoCancel.lua`, `Auctions.lua` |
| Disenchant deals | Item Sniper | the `Enchant*.lua` files |
| Mailbox, bank, bag check | Item Sniper | `Record.lua` (the mailbox), `Bank.lua`, `BagCheck.lua` |
| Recipes, reagent prices, the shopping order, crafting, cost of crafted goods, posting crafted goods | Crafting Buddy | `Recipes.lua`, `Prices.lua`, `Order.lua`, `Crafter.lua`, `Ledger.lua`, `Post.lua` |
| The old Crafting window inside Item Sniper (`Craft.lua`) | Item Sniper, switched off by default since 1.165.0; Crafting Buddy replaced it | do not build on it |
| Market recording and study data | AH Scanner | `AHScanner.lua` |
| Gold and item movement records, comparing ledgers | Gold Journal | `GoldJournal.lua` |
| Asking sellers by mail | AH Cold Call | `Scan.lua`, `MailPanel.lua` |
| Selling enchants in chat, buyer tracking, whispers, invites | Ench Seller Helper | `Whisper.lua`, `Window.lua` |
| Waylaid Crates and Merchant's Favor | Cheap Crates | `Scan.lua`, `Buy.lua` |
| A rule for every addon (Pause, layouts, options, log window) | `STANDARDS.md` here | the research file the entry names |

## 3. Where one addon depends on another

These are all of them (`tools/addon_map.py --check` fails when one side is renamed). Every one is optional at run
time: the caller checks the other addon is loaded and has the function. Changing either side of a row means
opening the other side too; nothing else crosses a repository line.

| Who asks | What it uses | Owned by | Why |
|---|---|---|---|
| Crafting Buddy `Gate.lua` | `ItemSniper.IsScanning()` | Item Sniper `ItemSniper.lua` | Crafting Buddy stands back while the sniper scans |
| Crafting Buddy `Prices.lua`, `Reader.lua` | `ItemSniper.Lowest(itemID)` returns price, age | Item Sniper `ItemSniper.lua` (`Flip.lowest`) | reuse a fresh reading instead of a second request |
| Crafting Buddy `Recipes.lua` (`/cb import`) | saved table `ItemSniperDB.craft.chars` | Item Sniper `Craft.lua` | one-time copy of recipes read by the old Crafting window |
| Item Sniper `Other.lua`, `Sell.lua` (`craftWarn`) | `CraftingBuddy.GetCost(itemID)` | Crafting Buddy `Ledger.lua` | cost of a crafted unit for profit and the sell warning |
| Item Sniper `Craft.lua` | `CraftingBuddy.Window.Toggle` | Crafting Buddy `Window.lua` | `/snipe craft` opens Crafting Buddy's window |
| Item Sniper `ItemSniper.lua` (Pause section) | `SnipeLite_SetPaused`, `SnipeLiteDB.paused`, `AHScanner_SetPaused`, `AHScannerDB.paused` | Snipe Lite, AH Scanner | pause boxes for the small tools in Item Sniper's settings |
| Snipe Lite (`/sl pull`) | `ItemSniperDB.items` (`itemID`, `maxPrice`) | Item Sniper | fill its list from the watch list |
| AH Scanner (list drop-downs) | `ItemSniperDB.items`, `ItemSniperDB.lists`, `SnipeLiteDB.list`, `SnipeLite_List` | Item Sniper, Snipe Lite | pick what to record |
| Gold Journal (`/gj tsm`) | `CraftingBuddyDB.ledger.lots`, `CraftingBuddy.CharKey`, `CraftingBuddy.Recipes.IsCraftedGood`, `ItemSniperDB.flip`, `ItemSniperDB.other` (lots: `qty`, `cost`), `TradeSkillMasterDB`, `TSM_API` | Crafting Buddy, Item Sniper, TSM | the reconcile test |

AH Cold Call, Ench Seller Helper and Cheap Crates touch no other addon of the owner's. Ench Seller Helper reads
TSM prices.

Changing the shape of a saved table named above (`ItemSniperDB.items`, `.lists`, `.flip`, `.other`, `.craft`,
`CraftingBuddyDB.ledger.lots`, `SnipeLiteDB.list`) is a cross-addon change.

## 4. The one shared thing: the auction house throttle

Every addon's requests draw on the same server throttle (quick start section 5, `research/AUCTION-HOUSE-SPEED.md`),
and the owner's rule is that sniping never gets slower. How each one stands back today:

- **Item Sniper:** `ItemSniper.Budget` (its own request budget) and the throttle check; it is the one the others yield to.
- **Crafting Buddy:** `Gate.lua` `G.Busy()`: the throttle, `ItemSniper.IsScanning()`, and a watch on every sending
  call by anyone in the last 3 s. The fullest gate; the model for a new addon.
- **Snipe Lite, AH Scanner, Cheap Crates (`ns.ThrottleReady()`), AH Cold Call:** only
  `C_AuctionHouse.IsThrottledMessageSystemReady()`. They do not know Item Sniper is scanning. Item Sniper can pause
  Snipe Lite and AH Scanner from its settings; nothing pauses the other two but their own Pause.

An addon that newly sends to the auction house gets a row in section 1 and a line here.

## 5. What to read for a job (and what not to)

The documents were written to be complete, not to be read whole every time. Sizes are in the facts table.

1. This page. Then only the owner's repository (section 2).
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
- A fresh checkout may sit on an old `claude/...` branch (the GitHub default branch of `crafting_buddy`,
  `cheap_crates` and this repository has not always been `main`). Always `git fetch origin main` and move to it
  before reading; a checkout that shows only documents is the sign.
- Work can be waiting on another chat's branch, not yet on `main` (S24). The repository's `docs/HANDOFF.md` and the
  project's memory say what is waiting; `main` alone does not.
- `ench_seller_helper/docs/WOW-ADDON-QUICKSTART.md` is an old copy of the quick start. Read the one here.
- The Drive folder (`G:\My Drive\Wow Add Ons`) can hold a newer build than `main` (AH Scanner did on 2026-12-22).

## 7. Facts, from the code

Written by `python3 tools/addon_map.py --write`. Do not edit by hand.

<!-- facts:begin (tools/addon_map.py --write) -->
| Addon folder | Repository | Version | Saved tables | Slash | Lua | Biggest files |
|---|---|---|---|---|---|---|
| `AHColdCall` | `AH_cold_call` | 0.4.1 | AHColdCallDB | `/ahcc` `/coldcall` | 57 KB in 6 files | MailPanel.lua 21 KB, Scan.lua 15 KB, Core.lua 10 KB |
| `CheapCrates` | `cheap_crates` | 0.8.0 | CheapCratesDB | `/cheapcrates` `/crates` | 176 KB in 9 files | UI.lua 48 KB, Core.lua 34 KB, Scan.lua 21 KB |
| `CraftingBuddy` | `crafting_buddy` | 0.66.0 | CraftingBuddyDB, CraftingBuddyPricesDB | `/cb` `/craftingbuddy` | 455 KB in 25 files | Post.lua 46 KB, Order.lua 44 KB, Window.lua 42 KB |
| `EnchSellerHelper` | `ench_seller_helper` | 0.68.0 | EnchSellerHelperDB, EnchSellerHelperCharDB | `/enchseller` `/esh` | 468 KB in 20 files | Window.lua 69 KB, EnchSellerHelper.lua 42 KB, Whisper.lua 36 KB |
| `AHScanner` | `item_sniper` | 0.1.0 | AHScannerDB | `/ahs` | 23 KB in 1 files | AHScanner.lua 23 KB |
| `GoldJournal` | `item_sniper` | 0.2.0 | GoldJournalDB | `/gj` `/goldjournal` | 20 KB in 1 files | GoldJournal.lua 20 KB |
| `ItemSniper` | `item_sniper` | 1.179.0 | ItemSniperDB, ItemSniperScanLog, ItemSniperMinListed, ItemSniperTrace | `/itemsniper` `/snipe` | 2048 KB in 49 files | ItemSniper.lua 417 KB, Sell.lua 149 KB, Flip.lua 141 KB |
| `SnipeLite` | `item_sniper` | 0.20.2 | SnipeLiteDB | `/sl` | 64 KB in 2 files | SnipeLite.lua 61 KB, List.lua 3 KB |

- **AHColdCall** sends to the auction house: RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, ReplicateItems. Also reaches: SendMail. Names other addons: ItemSniper (Scan.lua). Optional deps in the .toc: none.
- **CheapCrates** sends to the auction house: SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid. Also reaches: nothing. Names other addons: none. Optional deps in the .toc: none.
- **CraftingBuddy** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions, ReplicateItems. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, TSM_API. Names other addons: ItemSniper (Core.lua, Gate.lua, Prices.lua, Reader.lua, Recipes.lua). Optional deps in the .toc: ItemSniper, TradeSkillMaster.
- **EnchSellerHelper** sends to the auction house: SearchForItemKeys. Also reaches: SendChatMessage, SendWho, InviteUnit, TSM_API. Names other addons: none. Optional deps in the .toc: none.
- **AHScanner** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, RequestMoreCommoditySearchResults. Also reaches: nothing. Names other addons: ItemSniper (AHScanner.lua); SnipeLite (AHScanner.lua). Optional deps in the .toc: ItemSniper, SnipeLite.
- **GoldJournal** sends to the auction house: nothing. Also reaches: TSM_API, TradeSkillMasterDB. Names other addons: CraftingBuddy (GoldJournal.lua); ItemSniper (GoldJournal.lua). Optional deps in the .toc: TradeSkillMaster, CraftingBuddy.
- **ItemSniper** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, UseContainerItem, TSM_API. Names other addons: CraftingBuddy (Craft.lua, ItemSniper.lua, Other.lua); AHScanner (ItemSniper.lua); SnipeLite (ItemSniper.lua). Optional deps in the .toc: CraftingBuddy.
- **SnipeLite** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase. Also reaches: nothing. Names other addons: ItemSniper (SnipeLite.lua). Optional deps in the .toc: none.

What the documents cost to read whole (about 4 characters a token):

| Repository | Document | Size | About |
|---|---|---|---|
| `cheap_crates` | `README.md` | 20 KB | 5,200 tokens |
| `cheap_crates` | `CLAUDE.md` | 12 KB | 3,000 tokens |
| `crafting_buddy` | `CHANGELOG.md` | 91 KB | 23,300 tokens |
| `crafting_buddy` | `docs/FOUNDATION.md` | 32 KB | 8,300 tokens |
| `crafting_buddy` | `docs/CODE-OVERVIEW.md` | 15 KB | 3,800 tokens |
| `crafting_buddy` | `docs/ITEM-SNIPER-HANDOFF.md` | 11 KB | 2,800 tokens |
| `ench_seller_helper` | `CHANGELOG.md` | 96 KB | 24,700 tokens |
| `ench_seller_helper` | `docs/HANDOFF.md` | 45 KB | 11,500 tokens |
| `ench_seller_helper` | `docs/WOW-ADDON-QUICKSTART.md` | 42 KB | 10,700 tokens |
| `ench_seller_helper` | `docs/CODE-OVERVIEW.md` | 36 KB | 9,200 tokens |
| `item_sniper` | `CHANGELOG.md` | 417 KB | 106,700 tokens |
| `item_sniper` | `README.md` | 108 KB | 27,600 tokens |
| `item_sniper` | `docs/CODE-OVERVIEW.md` | 55 KB | 14,100 tokens |
| `item_sniper` | `docs/HANDOFF.md` | 51 KB | 13,100 tokens |
| `item_sniper` | `docs/SPEED.md` | 47 KB | 12,000 tokens |
| `item_sniper` | `SnipeLite/README.md` | 15 KB | 3,800 tokens |
| `item_sniper` | `CLAUDE.md` | 12 KB | 3,000 tokens |
| `item_sniper` | `docs/ARBITRAGE-GUIDE.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/LATER.md` | 10 KB | 2,500 tokens |
| `wow_addon_notes` | `WOW-ADDON-QUICKSTART.md` | 70 KB | 17,800 tokens |
| `wow_addon_notes` | `ADDON-MAP.md` | 17 KB | 4,400 tokens |
| `wow_addon_notes` | `research/AUCTION-HOUSE-SPEED.md` | 15 KB | 3,900 tokens |
| `wow_addon_notes` | `templates/CLAUDE-TEMPLATE.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `research/OPTIONS-MENUS.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `research/OFF-SWITCH.md` | 11 KB | 2,800 tokens |

Links between addons (`LINKS` in this script): all 14 found on both sides.
<!-- facts:end -->

## Keeping this page true

- **When a change adds, removes or renames something another addon uses**, or adds an addon, a saved table, a slash
  command or a new kind of auction house request: fix sections 1 to 4 here in the same chat, add the link to
  `LINKS` in `tools/addon_map.py`, and run it with `--write`.
- **At the end of any chat that raised a version:** `python3 tools/addon_map.py --write` and commit (it takes a
  second and reads nothing into the chat).
- `python3 tools/addon_map.py --check` exits 1 when a link's pattern has gone from either side.
