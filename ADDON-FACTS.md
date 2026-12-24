# Addon facts, from the code

Written by `python3 tools/addon_map.py --write`. Do not edit by hand, and do not read whole: `grep -n` for the
addon or the document. `ADDON-MAP.md` is the page to read; this is its look-up table.

| Addon folder | Repository | Version | Saved tables | Slash | Lua | Biggest files |
|---|---|---|---|---|---|---|
| `AHColdCall` | `AH_cold_call` | 0.4.1 | AHColdCallDB | `/ahcc` `/coldcall` | 57 KB in 6 files | MailPanel.lua 21 KB, Scan.lua 15 KB, Core.lua 10 KB |
| `CheapCrates` | `cheap_crates` | 0.13.0 | CheapCratesDB | `/cheapcrates` `/crates` | 210 KB in 11 files | UI.lua 63 KB, Core.lua 35 KB, Main.lua 23 KB |
| `CraftingBuddy` | `crafting_buddy` | 0.72.0 | CraftingBuddyDB, CraftingBuddyPricesDB | `/cb` `/craftingbuddy` | 485 KB in 26 files | Post.lua 50 KB, Order.lua 44 KB, Window.lua 42 KB |
| `EnchSellerHelper` | `ench_seller_helper` | 0.69.0 | EnchSellerHelperDB, EnchSellerHelperCharDB | `/enchseller` `/esh` | 470 KB in 20 files | Window.lua 71 KB, EnchSellerHelper.lua 43 KB, Whisper.lua 36 KB |
| `AHScanner` | `item_sniper` | 0.4.0 | AHScannerDB | `/ahs` | 52 KB in 2 files | AHScanner.lua 50 KB, Lists.lua 2 KB |
| `GoldJournal` | `item_sniper` | 0.2.0 | GoldJournalDB | `/gj` `/goldjournal` | 20 KB in 1 files | GoldJournal.lua 20 KB |
| `ItemSniper` | `item_sniper` | 1.191.0 | ItemSniperDB, ItemSniperScanLog, ItemSniperMinListed, ItemSniperTrace | `/itemsniper` `/snipe` | 2130 KB in 53 files | ItemSniper.lua 426 KB, Sell.lua 149 KB, Flip.lua 141 KB |
| `SnipeLite` | `item_sniper` | 0.22.0 | SnipeLiteDB | `/sl` | 69 KB in 2 files | SnipeLite.lua 66 KB, List.lua 3 KB |

- **AHColdCall** sends to the auction house: RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, ReplicateItems. Also reaches: SendMail. Names other addons: none. Optional deps in the .toc: none.
- **CheapCrates** sends to the auction house: SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid. Also reaches: nothing. Names other addons: ItemSniper (Owned.lua). Optional deps in the .toc: none.
- **CraftingBuddy** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions, ReplicateItems. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, TSM_API. Names other addons: ItemSniper (Cancel.lua, Core.lua, Gate.lua, Leftovers.lua, Prices.lua, Reader.lua, Recipes.lua). Optional deps in the .toc: ItemSniper, TradeSkillMaster.
- **EnchSellerHelper** sends to the auction house: SearchForItemKeys. Also reaches: SendChatMessage, SendWho, InviteUnit, TSM_API. Names other addons: none. Optional deps in the .toc: none.
- **AHScanner** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RequestMoreCommoditySearchResults. Also reaches: TSM_API. Names other addons: ItemSniper (AHScanner.lua); SnipeLite (AHScanner.lua). Optional deps in the .toc: ItemSniper, SnipeLite.
- **GoldJournal** sends to the auction house: nothing. Also reaches: TSM_API, TradeSkillMasterDB. Names other addons: CraftingBuddy (GoldJournal.lua); ItemSniper (GoldJournal.lua). Optional deps in the .toc: TradeSkillMaster, CraftingBuddy.
- **ItemSniper** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, UseContainerItem, TSM_API. Names other addons: CraftingBuddy (AHMode.lua, AutoCancel.lua, Craft.lua, Leftovers.lua, Other.lua); AHScanner (ItemSniper.lua); SnipeLite (ItemSniper.lua). Optional deps in the .toc: CraftingBuddy.
- **SnipeLite** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase. Also reaches: nothing. Names other addons: ItemSniper (SnipeLite.lua). Optional deps in the .toc: none.

What the documents cost to read whole (about 4 characters a token):

| Repository | Document | Size | About |
|---|---|---|---|
| `cheap_crates` | `README.md` | 21 KB | 5,400 tokens |
| `crafting_buddy` | `CHANGELOG.md` | 100 KB | 25,600 tokens |
| `crafting_buddy` | `docs/FOUNDATION.md` | 32 KB | 8,300 tokens |
| `crafting_buddy` | `docs/CODE-OVERVIEW.md` | 16 KB | 4,200 tokens |
| `crafting_buddy` | `docs/ITEM-SNIPER-HANDOFF.md` | 11 KB | 2,800 tokens |
| `ench_seller_helper` | `CHANGELOG.md` | 98 KB | 25,000 tokens |
| `ench_seller_helper` | `docs/HANDOFF-ARCHIVE.md` | 37 KB | 9,400 tokens |
| `ench_seller_helper` | `docs/CODE-OVERVIEW.md` | 36 KB | 9,200 tokens |
| `item_sniper` | `CHANGELOG.md` | 438 KB | 112,000 tokens |
| `item_sniper` | `README.md` | 107 KB | 27,500 tokens |
| `item_sniper` | `docs/CODE-OVERVIEW.md` | 61 KB | 15,500 tokens |
| `item_sniper` | `docs/SPEED.md` | 49 KB | 12,600 tokens |
| `item_sniper` | `docs/HANDOFF-ARCHIVE.md` | 45 KB | 11,600 tokens |
| `item_sniper` | `SnipeLite/README.md` | 16 KB | 4,100 tokens |
| `item_sniper` | `docs/HANDOFF.md` | 12 KB | 3,100 tokens |
| `item_sniper` | `AHScanner/README.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/ARBITRAGE-GUIDE.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/LATER.md` | 10 KB | 2,500 tokens |
| `wow_addon_notes` | `WOW-ADDON-QUICKSTART.md` | 75 KB | 19,300 tokens |
| `wow_addon_notes` | `research/AUCTION-HOUSE-SPEED.md` | 20 KB | 5,100 tokens |
| `wow_addon_notes` | `ADDON-MAP.md` | 14 KB | 3,500 tokens |
| `wow_addon_notes` | `research/OFF-SWITCH.md` | 13 KB | 3,400 tokens |
| `wow_addon_notes` | `research/OPTIONS-MENUS.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `CLAUDE.md` | 12 KB | 3,000 tokens |
| `wow_addon_notes` | `STANDARDS.md` | 11 KB | 2,900 tokens |

Links between addons (`LINKS` in this script): all 24 found on both sides.
