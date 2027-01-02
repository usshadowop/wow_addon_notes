# Addon facts, from the code

Written by `python3 tools/addon_map.py --write`. Do not edit by hand, and do not read whole: `grep -n` for the
addon or the document. `ADDON-MAP.md` is the page to read; this is its look-up table.

| Addon folder | Repository | Version | Saved tables | Slash | Lua | Biggest files |
|---|---|---|---|---|---|---|
| `AHColdCall` | `AH_cold_call` | 0.6.0 | AHColdCallDB | `/ahcc` `/coldcall` | 70 KB in 7 files | MailPanel.lua 23 KB, Scan.lua 15 KB, Columns.lua 11 KB |
| `CheapCrates` | `cheap_crates` | 0.14.0 | CheapCratesDB | `/cheapcrates` `/crates` | 222 KB in 12 files | UI.lua 64 KB, Core.lua 35 KB, Main.lua 24 KB |
| `CraftingBuddy` | `crafting_buddy` | 0.95.0 | CraftingBuddyDB, CraftingBuddyPricesDB | `/cb` `/craftingbuddy` | 617 KB in 33 files | Post.lua 60 KB, Window.lua 49 KB, Order.lua 45 KB |
| `EnchSellerHelper` | `ench_seller_helper` | 0.95.0 | EnchSellerHelperDB, EnchSellerHelperCharDB | `/enchseller` `/esh` | 619 KB in 24 files | Window.lua 76 KB, Restock.lua 49 KB, EnchSellerHelper.lua 46 KB |
| `AHScanner` | `item_sniper` | 0.4.0 | AHScannerDB | `/ahs` | 52 KB in 2 files | AHScanner.lua 50 KB, Lists.lua 2 KB |
| `GoldJournal` | `item_sniper` | 0.2.0 | GoldJournalDB | `/gj` `/goldjournal` | 20 KB in 1 files | GoldJournal.lua 20 KB |
| `ItemSniper` | `item_sniper` | 1.199.0 | ItemSniperDB, ItemSniperScanLog, ItemSniperMinListed, ItemSniperTrace | `/itemsniper` `/snipe` | 2182 KB in 56 files | ItemSniper.lua 427 KB, Sell.lua 150 KB, Flip.lua 143 KB |
| `SnipeLite` | `item_sniper` | 0.24.1 | SnipeLiteDB | `/sl` | 83 KB in 3 files | SnipeLite.lua 69 KB, Columns.lua 11 KB, List.lua 3 KB |

- **AHColdCall** sends to the auction house: RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, ReplicateItems. Also reaches: SendMail. Names other addons: none. Optional deps in the .toc: none.
- **CheapCrates** sends to the auction house: SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid. Also reaches: nothing. Names other addons: ItemSniper (Owned.lua). Optional deps in the .toc: none.
- **CraftingBuddy** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions, ReplicateItems. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, UseContainerItem, TSM_API. Names other addons: ItemSniper (Cancel.lua, Core.lua, Gate.lua, Leftovers.lua, Prices.lua, Reader.lua, Recipes.lua). Optional deps in the .toc: ItemSniper, TradeSkillMaster, AHWebData.
- **EnchSellerHelper** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase. Also reaches: SendChatMessage, SendWho, InviteUnit, TSM_API. Names other addons: ItemSniper (Restock.lua). Optional deps in the .toc: none.
- **AHScanner** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RequestMoreCommoditySearchResults. Also reaches: TSM_API. Names other addons: ItemSniper (AHScanner.lua); SnipeLite (AHScanner.lua). Optional deps in the .toc: ItemSniper, SnipeLite.
- **GoldJournal** sends to the auction house: nothing. Also reaches: TSM_API, TradeSkillMasterDB. Names other addons: CraftingBuddy (GoldJournal.lua); ItemSniper (GoldJournal.lua). Optional deps in the .toc: TradeSkillMaster, CraftingBuddy.
- **ItemSniper** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, UseContainerItem, TSM_API. Names other addons: CraftingBuddy (AHMode.lua, AutoCancel.lua, Craft.lua, Leftovers.lua, Other.lua, VendorSell.lua); AHScanner (ItemSniper.lua); SnipeLite (ItemSniper.lua). Optional deps in the .toc: CraftingBuddy.
- **SnipeLite** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase. Also reaches: nothing. Names other addons: ItemSniper (SnipeLite.lua). Optional deps in the .toc: none.

What the documents cost to read whole (about 4 characters a token):

| Repository | Document | Size | About |
|---|---|---|---|
| `cheap_crates` | `README.md` | 21 KB | 5,400 tokens |
| `cheap_crates` | `CHANGELOG.md` | 10 KB | 2,500 tokens |
| `crafting_buddy` | `CHANGELOG.md` | 135 KB | 34,600 tokens |
| `crafting_buddy` | `docs/FOUNDATION.md` | 32 KB | 8,300 tokens |
| `crafting_buddy` | `docs/CODE-OVERVIEW.md` | 20 KB | 5,100 tokens |
| `crafting_buddy` | `docs/ITEM-SNIPER-HANDOFF.md` | 11 KB | 2,800 tokens |
| `ench_seller_helper` | `CHANGELOG.md` | 126 KB | 32,300 tokens |
| `ench_seller_helper` | `docs/CODE-OVERVIEW.md` | 42 KB | 10,700 tokens |
| `ench_seller_helper` | `docs/HANDOFF-ARCHIVE.md` | 37 KB | 9,400 tokens |
| `ench_seller_helper` | `docs/HANDOFF.md` | 17 KB | 4,300 tokens |
| `ench_seller_helper` | `README.md` | 10 KB | 2,500 tokens |
| `item_sniper` | `CHANGELOG.md` | 451 KB | 115,400 tokens |
| `item_sniper` | `README.md` | 107 KB | 27,500 tokens |
| `item_sniper` | `docs/CODE-OVERVIEW.md` | 62 KB | 15,800 tokens |
| `item_sniper` | `docs/SPEED.md` | 51 KB | 13,100 tokens |
| `item_sniper` | `docs/HANDOFF-ARCHIVE.md` | 45 KB | 11,600 tokens |
| `item_sniper` | `SnipeLite/README.md` | 17 KB | 4,200 tokens |
| `item_sniper` | `docs/HANDOFF.md` | 15 KB | 3,800 tokens |
| `item_sniper` | `AHScanner/README.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/ARBITRAGE-GUIDE.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/LATER.md` | 10 KB | 2,500 tokens |
| `wow_addon_notes` | `WOW-ADDON-QUICKSTART.md` | 87 KB | 22,400 tokens |
| `wow_addon_notes` | `research/AUCTION-HOUSE-SPEED.md` | 20 KB | 5,100 tokens |
| `wow_addon_notes` | `ADDON-MAP.md` | 18 KB | 4,700 tokens |
| `wow_addon_notes` | `research/OFF-SWITCH.md` | 13 KB | 3,400 tokens |
| `wow_addon_notes` | `STANDARDS.md` | 13 KB | 3,300 tokens |
| `wow_addon_notes` | `research/OPTIONS-MENUS.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `CLAUDE.md` | 12 KB | 3,000 tokens |

Links between addons (`LINKS` in this script): 
- GONE: Recipe Deals, `wow_addon/addons/RecipeDeals/RecipeDeals/Scan.lua` no longer has /sniper\.IsScanning/ (link Recipe Deals -> Item Sniper)
- GONE: Recipe Deals, `wow_addon/addons/RecipeDeals/RecipeDeals/Favor.lua` no longer has /ns\.PlanFavor/ (link Recipe Deals -> Cheap Crates)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /ItemSniper\.Pause\.set/ (link AH Suite -> Item Sniper)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /SnipeLite_SetPaused/ (link AH Suite -> Snipe Lite)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /AHScanner_SetPaused/ (link AH Suite -> AH Scanner)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /CraftingBuddy\.SetPaused/ (link AH Suite -> Crafting Buddy)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /CheapCrates\.ns\.SetPaused/ (link AH Suite -> Cheap Crates)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /CheapCrates\.ns/ (link AH Suite -> Cheap Crates)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /RecipeDeals\.SetPaused/ (link AH Suite -> Recipe Deals)
- GONE: Recipe Deals, `wow_addon/addons/RecipeDeals/RecipeDeals/RecipeDeals.lua` no longer has /function A\.SetPaused/ (link AH Suite -> Recipe Deals)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /EnchSellerHelper\.setPaused/ (link AH Suite -> Ench Seller Helper)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /AHColdCall\.SetPaused/ (link AH Suite -> AH Cold Call)
- GONE: AH Suite, `wow_addon/addons/AHSuite/AHSuite/AHSuite.lua` no longer has /GoldJournal_SetPaused/ (link AH Suite -> Gold Journal)
