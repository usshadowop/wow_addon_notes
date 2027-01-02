#!/usr/bin/env python3
"""The facts behind ADDON-MAP.md (kept in ADDON-FACTS.md, which a chat greps rather than reads), read from the checkouts so no chat has to read the repositories for them.

    python3 tools/addon_map.py [folder holding the repositories]    print the facts
    python3 tools/addon_map.py --write [folder]                     write them to ADDON-FACTS.md
    python3 tools/addon_map.py --check [folder]                     only say whether a link in LINKS has gone

The folder defaults to the one this repository sits in (the checkouts are side by side in a project chat).
Bring every checkout to its newest main first; the script reads files, it does not fetch.

For each addon (any folder with a .toc, two levels down): version, saved tables, slash commands, how much Lua,
its biggest files, the auction house calls that send a message, the other addons it names, and what its documents
cost to read. Then LINKS: every place where one addon depends on another's name. A link whose pattern is no longer
found is printed as GONE: one side was renamed or removed, and the other side needs a look.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS_HEAD = """# Addon facts, from the code

Written by `python3 tools/addon_map.py --write`. Do not edit by hand, and do not read whole: `grep -n` for the
addon or the document. `ADDON-MAP.md` is the page to read; this is its look-up table.

"""


def code(s):
    """Lua without its comments, so that a name in a comment is not counted as a link."""
    s = re.sub(r"--\[(=*)\[.*?\]\1\]", "", s, flags=re.S)
    return re.sub(r"--[^\n]*", "", s)

# The calls that send an auction house message (quick start, section 5): they share the one throttle.
SENDERS = ["SendBrowseQuery", "SearchForItemKeys", "RequestMoreBrowseResults", "SendSearchQuery", "SendSellSearchQuery",
           "RefreshCommoditySearchResults", "RefreshItemSearchResults", "RequestMoreCommoditySearchResults",
           "RequestMoreItemSearchResults", "StartCommoditiesPurchase", "ConfirmCommoditiesPurchase", "PlaceBid",
           "PostCommodity", "PostItem", "CancelAuction", "QueryOwnedAuctions", "ReplicateItems"]
# Other things that reach outside the addon.
OUTSIDE = ["SendMail", "TakeInboxItem", "TakeInboxMoney", "SendChatMessage", "SendWho", "BuyMerchantItem",
           "UseContainerItem", "InviteUnit", "TSM_API", "TradeSkillMasterDB"]

# Where one addon depends on a name another addon owns: (who depends, file, pattern there, who owns, file, pattern).
# Paths are from the folder holding the repositories. Add a row when a new link is built; --check keeps them honest.
LINKS = [
    ("Item Sniper", "item_sniper/ItemSniper/AHMode.lua", r"CB\.SetIdle",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Core.lua", r"function CB\.SetIdle"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Core.lua", r"mode\.house",
     "Item Sniper", "item_sniper/ItemSniper/AHMode.lua", r"function M\.house"),
    ("Cheap Crates", "cheap_crates/CheapCrates/Owned.lua", r"IS\.AutoPost\.pick",
     "Item Sniper", "item_sniper/ItemSniper/AutoPost.lua", r"function AP\.pick"),
    ("Cheap Crates", "cheap_crates/CheapCrates/Owned.lua", r"f\.autoItems",
     "Item Sniper", "item_sniper/ItemSniper/Flip.lua", r"f\.autoItems"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Gate.lua", r"IS\.IsScanning",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"function ItemSniper\.IsScanning"),
    ("Ench Seller Helper", "ench_seller_helper/EnchSellerHelper/Restock.lua", r"IS\.IsScanning",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"function ItemSniper\.IsScanning"),
    ("Recipe Deals", "wow_addon/addons/RecipeDeals/RecipeDeals/Scan.lua", r"sniper\.IsScanning",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"function ItemSniper\.IsScanning"),
    ("Recipe Deals", "wow_addon/addons/RecipeDeals/RecipeDeals/Favor.lua", r"ns\.PlanFavor",
     "Cheap Crates", "cheap_crates/CheapCrates/Core.lua", r"function ns\.PlanFavor"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Prices.lua", r"IS\.Lowest",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"function ItemSniper\.Lowest"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Reader.lua", r"IS\.Lowest",
     "Item Sniper", "item_sniper/ItemSniper/Flip.lua", r"Flip\.lowest"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Recipes.lua", r"ItemSniperDB",
     "Item Sniper", "item_sniper/ItemSniper/Craft.lua", r"craft\.chars"),
    ("Item Sniper", "item_sniper/ItemSniper/Craft.lua", r"CB\.IsCraftedGood",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Ledger.lua", r"function CB\.IsCraftedGood"),
    ("Item Sniper", "item_sniper/ItemSniper/AutoCancel.lua", r"CB\.CancelInfo",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Cancel.lua", r"function CB\.CancelInfo"),
    ("Item Sniper", "item_sniper/ItemSniper/AutoCancel.lua", r"CB\.JudgeListings",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Cancel.lua", r"function CB\.JudgeListings"),
    ("Item Sniper", "item_sniper/ItemSniper/Leftovers.lua", r'"CraftPays"',
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Cancel.lua", r"function CB\.CraftPays"),
    ("Item Sniper", "item_sniper/ItemSniper/Leftovers.lua", r'"IsNewFloor"',
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Cancel.lua", r"function CB\.IsNewFloor"),
    ("Item Sniper", "item_sniper/ItemSniper/VendorSell.lua", r"CB\.VendorGoods",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Leftovers.lua", r"function CB\.VendorGoods"),
    ("Crafting Buddy", "crafting_buddy/CraftingBuddy/Cancel.lua", r"AC\.coversCrafted",
     "Item Sniper", "item_sniper/ItemSniper/AutoCancel.lua", r"function AC\.coversCrafted"),
    ("Item Sniper", "item_sniper/ItemSniper/Other.lua", r"CB\.GetCost",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Ledger.lua", r"function CB\.GetCost"),
    ("Item Sniper", "item_sniper/ItemSniper/Craft.lua", r'rawget\(_G, "CraftingBuddy"\)',
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Window.lua", r"function W\.Toggle"),
    ("Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"SnipeLite_SetPaused",
     "Snipe Lite", "item_sniper/SnipeLite/SnipeLite.lua", r"function SnipeLite_SetPaused"),
    ("Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"AHScanner_SetPaused",
     "AH Scanner", "item_sniper/AHScanner/AHScanner.lua", r"function AHScanner_SetPaused"),
    ("Snipe Lite", "item_sniper/SnipeLite/SnipeLite.lua", r"ItemSniperDB\.items",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"db\.items"),
    ("AH Scanner", "item_sniper/AHScanner/AHScanner.lua", r"ItemSniperDB\.lists",
     "Item Sniper", "item_sniper/ItemSniper/ItemSniper.lua", r"db\.lists"),
    ("AH Scanner", "item_sniper/AHScanner/AHScanner.lua", r"SnipeLiteDB\.list|SnipeLite_List",
     "Snipe Lite", "item_sniper/SnipeLite/List.lua", r"SnipeLite_List"),
    ("Gold Journal", "item_sniper/GoldJournal/GoldJournal.lua", r"cbdb\.ledger",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Ledger.lua", r"ledger\.lots"),
    ("Gold Journal", "item_sniper/GoldJournal/GoldJournal.lua", r"isdb\.flip",
     "Item Sniper", "item_sniper/ItemSniper/Flip.lua", r"db\.flip"),
    ("Gold Journal", "item_sniper/GoldJournal/GoldJournal.lua", r"isdb\.other",
     "Item Sniper", "item_sniper/ItemSniper/Other.lua", r"db\.other"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"ItemSniper\.Pause\.set",
     "Item Sniper", "item_sniper/ItemSniper/Pause.lua", r"function P\.set\("),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"SnipeLite_SetPaused",
     "Snipe Lite", "item_sniper/SnipeLite/SnipeLite.lua", r"function SnipeLite_IsPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"AHScanner_SetPaused",
     "AH Scanner", "item_sniper/AHScanner/AHScanner.lua", r"function AHScanner_IsPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"CraftingBuddy\.SetPaused",
     "Crafting Buddy", "crafting_buddy/CraftingBuddy/Core.lua", r"function CB\.SetPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"CheapCrates\.ns\.SetPaused",
     "Cheap Crates", "cheap_crates/CheapCrates/Pause.lua", r"function ns\.SetPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"CheapCrates\.ns",
     "Cheap Crates", "cheap_crates/CheapCrates/Core.lua", r"CC\.ns = ns"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"RecipeDeals\.SetPaused",
     "Recipe Deals", "wow_addon/addons/RecipeDeals/RecipeDeals/RecipeDeals.lua", r"function A\.SetPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"EnchSellerHelper\.setPaused",
     "Ench Seller Helper", "ench_seller_helper/EnchSellerHelper/Pause.lua", r"function ESH\.setPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"AHColdCall\.SetPaused",
     "AH Cold Call", "AH_cold_call/AHColdCall/Pause.lua", r"function CC\.SetPaused"),
    ("AH Suite", "wow_addon/addons/AHSuite/AHSuite/AHSuite.lua", r"GoldJournal_SetPaused",
     "Gold Journal", "item_sniper/GoldJournal/GoldJournal.lua", r"function GoldJournal_SetPaused"),
]


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def addons(root):
    """Every folder with a .toc of its own name, one or two levels under root."""
    found = []
    for repo in sorted(os.listdir(root)):
        rp = os.path.join(root, repo)
        if not os.path.isdir(os.path.join(rp, ".git")):
            continue
        for name in sorted(os.listdir(rp)):
            toc = os.path.join(rp, name, name + ".toc")
            if os.path.isfile(toc):
                found.append((repo, name, os.path.join(rp, name), toc))
    return found


def kb(n):
    return "%d KB" % round(n / 1024.0) if n >= 1024 else "%d B" % n


def facts(root):
    out = []
    found = addons(root)
    names = [name for _, name, _, _ in found]
    out.append("| Addon folder | Repository | Version | Saved tables | Slash | Lua | Biggest files |")
    out.append("|---|---|---|---|---|---|---|")
    detail = []
    for repo, name, folder, toc in found:
        head = dict(re.findall(r"^## ([A-Za-z]+): *(.*?)\s*$", read(toc) or "", re.M))
        saved = ", ".join(x for x in [head.get("SavedVariables"), head.get("SavedVariablesPerCharacter")] if x)
        files, total, text = [], 0, {}
        for base, _, fs in os.walk(folder):
            for f in fs:
                if f.endswith(".lua"):
                    p = os.path.join(base, f)
                    s = read(p) or ""
                    text[os.path.relpath(p, folder)] = s
                    files.append((len(s.encode("utf-8")), os.path.relpath(p, folder)))
                    total += len(s.encode("utf-8"))
        files.sort(reverse=True)
        allt = "\n".join(text.values())
        slash = sorted(set(re.findall(r'SLASH_[A-Z0-9_]+ *= *"(/[^"]+)"', allt)))
        big = ", ".join("%s %s" % (f, kb(n)) for n, f in files[:3])
        out.append("| `%s` | `%s` | %s | %s | %s | %s in %d files | %s |" % (
            name, repo, head.get("Version", "?"), saved or "none", " ".join("`%s`" % s for s in slash) or "none",
            kb(total), len(files), big))
        sends = [s for s in SENDERS if re.search(r"\b%s\b" % s, allt)]
        outside = [s for s in OUTSIDE if re.search(r"\b%s\b" % s, allt)]
        others = []
        for other in names:
            if other == name:
                continue
            where = sorted(f for f, s in text.items() if re.search(r"\b%s(DB|_[A-Za-z]+|\b)" % other, code(s)))
            if where:
                others.append("%s (%s)" % (other, ", ".join(where)))
        detail.append("- **%s** sends to the auction house: %s. Also reaches: %s. Names other addons: %s. Optional deps in the .toc: %s." % (
            name, ", ".join(sends) or "nothing", ", ".join(outside) or "nothing", "; ".join(others) or "none",
            head.get("OptionalDeps", "none")))
    out.append("")
    out.extend(detail)
    out.append("")
    out.append("What the documents cost to read whole (about 4 characters a token):")
    out.append("")
    out.append("| Repository | Document | Size | About |")
    out.append("|---|---|---|---|")
    for repo in sorted(set(r for r, _, _, _ in found)) + ["wow_addon_notes"]:
        rp = os.path.join(root, repo)
        docs = []
        for base, dirs, fs in os.walk(rp):
            dirs[:] = [d for d in dirs if d not in (".git", "tests", "archive")]
            for f in fs:
                if f.endswith(".md"):
                    p = os.path.join(base, f)
                    docs.append((os.path.getsize(p), os.path.relpath(p, rp)))
        for n, f in sorted(docs, reverse=True):
            if n >= 10000:
                out.append("| `%s` | `%s` | %s | %s tokens |" % (repo, f, kb(n), "{:,}".format(int(round(n / 4.0, -2)))))
    out.append("")
    out.append("Links between addons (`LINKS` in this script): " + links(root)[0])
    return "\n".join(out)


def links(root):
    gone = []
    for who, f1, p1, owner, f2, p2 in LINKS:
        for label, f, p in ((who, f1, p1), (owner, f2, p2)):
            s = read(os.path.join(root, f))
            if s is None or not re.search(p, s):
                gone.append("GONE: %s, `%s` no longer has /%s/ (link %s -> %s)" % (label, f, p, who, owner))
    if gone:
        return "\n" + "\n".join("- " + g for g in gone), False
    return "all %d found on both sides." % len(LINKS), True


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    root = os.path.abspath(args[0]) if args else os.path.dirname(HERE)
    if "--check" in argv:
        text, ok = links(root)
        print("Links: " + text)
        return 0 if ok else 1
    block = facts(root)
    if "--write" in argv:
        with open(os.path.join(HERE, "ADDON-FACTS.md"), "w", encoding="utf-8") as f:
            f.write(FACTS_HEAD + block + "\n")
        print("ADDON-FACTS.md written.")
    else:
        print(block)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
