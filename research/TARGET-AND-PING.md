# Finding a player: target, mark and ping them from a click

How an addon can show its user where another player is standing (for example someone who whispered them):
target them, put a raid marker over them and ping them, all with one click. A worked example is Ench Seller
Helper's answers box, [`EnchSellerHelper/Find.lua`](https://github.com/usshadowop/Ench_seller_helper/blob/main/EnchSellerHelper/Find.lua)
(its header comment and `F.macro`).

## Why a secure button

- **[source]** `TargetUnit` is protected, so an addon can't target anyone from its own code. Use a secure
  button instead: `CreateFrame("Button", name, parent, "SecureActionButtonTemplate,UIPanelButtonTemplate")` with
  `SetAttribute("type", "macro")` and `SetAttribute("macrotext", "...")`. A click runs the text as a macro
  (`C_Macro.RunMacroText`, `SecureTemplates.lua`).
- **[doc]** `C_Ping.SendMacroPing` is `HasRestrictions`, so each ping needs its own click. A timer can't ping
  again by itself.
- **[source]** By default the button acts on the press or the release, depending on the `ActionButtonUseKeyDown`
  CVar. Set `SetAttribute("useOnKeyDown", false)` and `RegisterForClicks("LeftButtonUp")` so that `PostClick` runs
  after the macro and can check the result (`UnitExists("target")`, `UnitName("target")`).
- **[source]** In combat (`InCombatLockdown()`) an addon can't change a secure button's attributes, or show, hide
  or resize it or the frames that hold it. Queue those changes until `PLAYER_REGEN_ENABLED`. Keep secure buttons
  in a small frame of their own, not inside a big window that the addon reshapes all the time.

## The macro

```
/cleartarget
/targetexact Name
/tm [@target,exists] !1
/ping [@target,exists] 3
```

- **[source]** All of these are in the `forever` branch's slash commands. `/targetexact`, `/cleartarget` and `/tm`
  are in `Shared/SlashCommands.lua`. `/ping` is in `Blizzard_ChatFrameBase/Mainline/SlashCommandsOverrides.lua`
  and goes through `C_Ping.SendMacroPing`. `Blizzard_PingUI` loads on Forever.
- `/targetexact` (`TargetUnit(name, true)`) never picks a look-alike name the way `/tar` can. **[game]** It only
  finds someone near enough to be in sight.
- Clear the target first, and put `[@target,exists]` on every later line, so that when the player isn't found,
  nobody else gets marked or pinged.
- **[source]** `/ping` takes the numbers 1 to 6 for the ping types (`Enum.PingSubjectType`; 3 is On My Way). A
  number doesn't depend on the client's language. `/tm !n` never toggles the marker off.
- **[game]** Pings and markers work with **no group**. They show to you and your group only.
- **[unverified]** On an NPC: `/tm` aimed at a vendor NPC got the "blocked from an action" box naming
  `SetRaidTarget()` (Crafting Buddy 0.38.0's vendor finder, 2026-12-17), while the target and `/ping` went through.
  That build tainted `SlashCmdList` itself (see the quick start, "Never assign a Blizzard global"), and the same box
  later hit `/tm` on players from another addon, so the NPC block was most likely that taint. Until `/tm` on an NPC
  is tried again from a clean build, a macro that finds an NPC targets and pings only.

## Surnames

- **[game]** Forever players can have surnames. The nameplate shows "Pub Axe". A whisper and the second value of
  `UnitName` give it like a realm ("Pub-Axe"). `/targetexact Pub-Axe` finds nobody.
- **[source]** `UnitName(unit)` returns name, surname (`Blizzard_FrameXMLUtil/Camelot/NameUtil.lua`). The
  separator is a space (`Shared/SlashCommands.lua`).
- **[game]** This works: try `/targetexact Pub Axe`, then `/targetexact [noexists] Pub-Axe`, then
  `/targetexact [noexists] Pub`. Which of the three hits is not known.

## Did the ping go out?

- **[source]** `/ping` returns nothing. The game's `PingManager:SendMacroPing` -> `SendPing`
  (`Blizzard_PingUI/Blizzard_PingManager.lua`) gets an `Enum.PingResult` at once. When the result isn't Success,
  it shows the reason through `C_PingSecure.DisplayError`. The reasons include spamming, disabled by the leader or
  in settings, out of ping area and squelched; `FailedSilent` shows nothing.
- **[source]** The addon event `PING_SYSTEM_ERROR` (`PingManagerDocumentation.lua`) carries that error text.
  `C_Ping.GetCooldownInfo()` gives `{ startTimeMs, endTimeMs }`.
- **[unverified]** The link between `DisplayError` and `PING_SYSTEM_ERROR` is an inference; no Lua shows it.
  Treat it like this: targeted, and no `PING_SYSTEM_ERROR` during the click or about 2 seconds after, means pinged.

## Talking to them

- **[source]** `ChatFrameUtil.SendTell(name)` opens the chat box with a whisper to them, and nothing is sent until
  the user presses Enter. It needs no hardware event.
- Sending chat from code (`C_ChatInfo.SendChatMessage`) is restricted: see the quick start, section 3.
