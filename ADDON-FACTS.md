# Addon facts, from the code

Written by `python3 tools/addon_map.py --write`. Do not edit by hand, and do not read whole: `grep -n` for the
addon or the document. `ADDON-MAP.md` is the page to read; this is its look-up table.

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

- **AHColdCall** sends to the auction house: RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, ReplicateItems. Also reaches: SendMail. Names other addons: none. Optional deps in the .toc: none.
- **CheapCrates** sends to the auction house: SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid. Also reaches: nothing. Names other addons: none. Optional deps in the .toc: none.
- **CraftingBuddy** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions, ReplicateItems. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, TSM_API. Names other addons: ItemSniper (Core.lua, Gate.lua, Prices.lua, Reader.lua, Recipes.lua). Optional deps in the .toc: ItemSniper, TradeSkillMaster.
- **EnchSellerHelper** sends to the auction house: SearchForItemKeys. Also reaches: SendChatMessage, SendWho, InviteUnit, TSM_API. Names other addons: none. Optional deps in the .toc: none.
- **AHScanner** sends to the auction house: SearchForItemKeys, SendSearchQuery, RefreshCommoditySearchResults, RequestMoreCommoditySearchResults. Also reaches: nothing. Names other addons: ItemSniper (AHScanner.lua); SnipeLite (AHScanner.lua). Optional deps in the .toc: ItemSniper, SnipeLite.
- **GoldJournal** sends to the auction house: nothing. Also reaches: TSM_API, TradeSkillMasterDB. Names other addons: CraftingBuddy (GoldJournal.lua); ItemSniper (GoldJournal.lua). Optional deps in the .toc: TradeSkillMaster, CraftingBuddy.
- **ItemSniper** sends to the auction house: SendBrowseQuery, SearchForItemKeys, RequestMoreBrowseResults, SendSearchQuery, SendSellSearchQuery, RefreshCommoditySearchResults, RefreshItemSearchResults, RequestMoreCommoditySearchResults, RequestMoreItemSearchResults, StartCommoditiesPurchase, ConfirmCommoditiesPurchase, PlaceBid, PostCommodity, PostItem, CancelAuction, QueryOwnedAuctions. Also reaches: TakeInboxItem, TakeInboxMoney, BuyMerchantItem, UseContainerItem, TSM_API. Names other addons: CraftingBuddy (Craft.lua, Other.lua); AHScanner (ItemSniper.lua); SnipeLite (ItemSniper.lua). Optional deps in the .toc: CraftingBuddy.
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
| `ench_seller_helper` | `docs/WOW-ADDON-QUICKSTART.md` | 42 KB | 10,700 tokens |
| `ench_seller_helper` | `docs/HANDOFF-ARCHIVE.md` | 37 KB | 9,400 tokens |
| `ench_seller_helper` | `docs/CODE-OVERVIEW.md` | 36 KB | 9,200 tokens |
| `item_sniper` | `CHANGELOG.md` | 417 KB | 106,700 tokens |
| `item_sniper` | `README.md` | 108 KB | 27,600 tokens |
| `item_sniper` | `docs/CODE-OVERVIEW.md` | 55 KB | 14,100 tokens |
| `item_sniper` | `docs/SPEED.md` | 47 KB | 12,000 tokens |
| `item_sniper` | `docs/HANDOFF-ARCHIVE.md` | 29 KB | 7,500 tokens |
| `item_sniper` | `docs/HANDOFF.md` | 22 KB | 5,800 tokens |
| `item_sniper` | `SnipeLite/README.md` | 15 KB | 3,800 tokens |
| `item_sniper` | `CLAUDE.md` | 12 KB | 3,000 tokens |
| `item_sniper` | `docs/ARBITRAGE-GUIDE.md` | 10 KB | 2,600 tokens |
| `item_sniper` | `docs/LATER.md` | 10 KB | 2,500 tokens |
| `wow_addon_notes` | `WOW-ADDON-QUICKSTART.md` | 70 KB | 17,800 tokens |
| `wow_addon_notes` | `research/AUCTION-HOUSE-SPEED.md` | 15 KB | 3,900 tokens |
| `wow_addon_notes` | `templates/CLAUDE-TEMPLATE.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `research/OPTIONS-MENUS.md` | 12 KB | 3,100 tokens |
| `wow_addon_notes` | `ADDON-MAP.md` | 11 KB | 2,800 tokens |
| `wow_addon_notes` | `research/OFF-SWITCH.md` | 11 KB | 2,800 tokens |

Links between addons (`LINKS` in this script): all 15 found on both sides.
