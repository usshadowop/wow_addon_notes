# The profession window (C_TradeSkillUI) and your professions

What the Forever client hands an addon about recipes and professions, learned building Item Sniper's Crafting window
(`ItemSniper/Craft.lua` in `usshadowop/item_sniper` is the worked example). Client build 1.60.1 unless said otherwise.

## Reading recipes

- The game hands over a profession's recipes only while that profession's window is open. [game, 1.60.1] An addon
  that wants them later keeps its own copy (per character, in SavedVariables).
- `C_TradeSkillUI.GetBaseProfessionInfo()` names the open profession (`professionName`, `professionID` = the skill
  line, `skillLevel`, `maxSkillLevel`). [doc] When the base has skill 0, `GetChildProfessionInfo()` has it. [game]
- `GetAllRecipeIDs()`, or `GetFilteredRecipeIDs()` when that is empty; `GetRecipeInfo(id)` with `learned`,
  `isDummyRecipe`; `GetRecipeSchematic(id, false)` with `outputItemID`, `quantityMin` and
  `reagentSlotSchematics[]` (`quantityRequired`, `required`, `reagents[].itemID`). [game, 1.60.1]
- Skip linked, guild and NPC professions: `IsTradeSkillLinked()`, `IsTradeSkillGuild()`, `IsNPCCrafting()`. [doc]
- The list arrives in pieces: read half a second after `TRADE_SKILL_SHOW`, `TRADE_SKILL_LIST_UPDATE` and
  `TRADE_SKILL_DATA_SOURCE_CHANGED`, and never drop a saved recipe because a read lacks it (the window's filters hide
  some). [game, 1.60.1]

## Skill-ups: whether a craft raises your skill

- `GetRecipeInfo(id).relativeDifficulty` is an `Enum.TradeskillRelativeDifficulty`: 0 Optimal, 1 Medium, 2 Easy,
  3 Trivial. `numSkillUps` is the skill points a craft gives, `canSkillUp` whether it gives any. [doc]
- Blizzard's own recipe list (`Blizzard_ProfessionsTemplates/Blizzard_ProfessionsRecipeList.lua`, forever branch)
  shows the skill-up icon only when `canSkillUp` and the profession is not guild or NPC, with the atlases
  `Professions-Icon-Skill-High` (Optimal), `-Medium` (Medium), `-Low` (Easy) and no icon for Trivial; the number of
  skill-ups is shown only when more than one and Optimal. [source]
- Like the rest, these come only while the window is open, so a saved copy goes stale as the skill rises. [game]
- The classic colours (orange, yellow, green, grey) are the convention; the exact RGB Forever uses for
  `DIFFICULT_DIFFICULTY_COLOR` and friends was not found in the forever branch. [unverified]

## What you can craft now

- `C_TradeSkillUI.GetCraftableCount(recipeSpellID)` returns how many times a recipe can be made; the game's list
  shows it as ` [N] ` after the name and only when above 0. [doc, source] Whether it answers with the window closed
  is not checked [unverified]; Item Sniper counts it itself from the saved reagents and `C_Item.GetItemCount(id,
  false)` (bags only), recounting on `BAG_UPDATE_DELAYED` and when its window opens, which keeps it off the frame
  loop. [sim]

## Crafting stations and crafting from an addon

- `C_TradeSkillUI.GetRecipeRequirements(recipeID)` returns a list of `{ name, met, type }`, `type` an
  `Enum.RecipeRequirementType`: 0 SpellFocus (an anvil, forge, spinning wheel and the like), 1 Totem, 2 Area. [doc,
  forever branch: `TradeSkillUIDocumentation.lua`, `TradeSkillUITypesDocumentation.lua`] Whether Forever's server
  fills it for vanilla recipes is not yet seen in game. [unverified] `IsNearProfessionSpellFocus(profession)` is what
  Blizzard's frame uses to enable the crafting orders tab. [source]
- `C_TradeSkillUI.CraftRecipe(recipeSpellID, numCasts, craftingReagents, recipeLevel, orderID, applyConcentration)`
  is documented without a protected flag, so an addon may call it. [doc] Whether it needs the profession window open
  or a hardware event on Forever is not yet tested. [unverified]
- **Opening a profession from an addon can raise a silent `ADDON_ACTION_BLOCKED` for `UNKNOWN()`.** Seen in game
  (Crafting Buddy 0.53.0, 2026-12-21): the next-step key opened Enchanting with `C_TradeSkillUI.OpenTradeSkill` while
  Tailoring had been open; the event named the addon and `UNKNOWN()`, and the window opened and the craft went
  through anyway. [game] That the refused call is inside Blizzard's own window code, run from the addon's call, is
  inferred from the timing, not traced. [unverified] Crafting Buddy 0.53.1 logs it as a note within a few seconds of
  its own open instead of reporting it as an error.
- **Do not call `CraftRecipe` again while your own batch is still casting.** Seen in game (Crafting Buddy 0.12.7):
  a scroll-wheel button that called `CraftRecipe(id, 33)` on every tick made one Bolt of Woolen Cloth per tick. The
  likely cause is that a call in the short gap between two casts, when `UnitCastingInfo` is nil, stopped the game's
  repeat [unverified: inferred, not traced]. Keep a record of the batch you started (id, count), count its
  `UNIT_SPELLCAST_SUCCEEDED`, end it on `UNIT_SPELLCAST_INTERRUPTED` / `_FAILED` or after a few seconds with no cast,
  and ignore presses until then. Set the record *before* calling `CraftRecipe`, in case the events fire during it.
- **Auction house buying and posting do not stop a craft.** Confirmed in game by the owner (Crafting Buddy 0.14.0,
  2026-12-17): a commodity purchase and a post went through while a `CraftRecipe` batch was casting, and the batch
  went on. [game] So an addon can buy and post during a batch; it only must not start another craft until the
  batch is done (above).

## Your professions, without a window

- `GetProfessions()` returns indices for the character's professions; on the forever branch Blizzard's own
  professions frame reads seven (`prim1, prim2, sec1 .. sec5`) and the professions book five
  (`prof1, prof2, firstAid, fishing, cooking`), nil where there is none. Read all seven. [source]
- `GetProfessionInfo(index)` returns `name, texture, rank, maxRank, numSpells, spellOffset, skillLine, rankModifier,
  specializationIndex, specializationOffset, skillLineName`. [source] `skillLine` is the same number as
  `GetBaseProfessionInfo().professionID` for the open window. [unverified: both are documented as the skill line,
  not yet matched in game]
- `SKILL_LINES_CHANGED` fires when a profession is learned or unlearned (Blizzard's professions book redraws on it).
  [source] Right after login the list can be empty for a moment: treat "no profession listed" as "not loaded yet",
  not as "none". [unverified]

## Recipes sold for Merchant's Favor

- The crate vendors sell 308 recipes for Merchant's Favor; by the item tables of build 1.60.1.71619, 300 bind when
  picked up. Only 8 can be traded, all Engineering schematics (items 264201 to 264206, 264209, 264211; 45 or 180 Favor).
  Prices from a player guide (wow-professions.com), not read from the vendor. [doc, 2027-01-01]
