# Options menus: the cog button and the AddOns settings page

**The owner's standard for every addon.** Each addon offers its options in two places, and both show the same
settings:

1. **A cog button next to the close X** on the addon's main window. Clicking it opens a pop-up options menu
   right there, without leaving the window.
2. **A page in the game's own options**: Game Menu (Escape) > Options > AddOns > the addon's name.

A setting changed in one place shows its new value in the other at once. Both read and write the same saved
variables table. An addon with no main window (a pure background helper) still has the AddOns page, and its
slash command with no arguments opens that page.

This file is general: it says how to build both on this client. What each addon puts in its menu stays in that
addon's repository. Everything below was read on the `forever` branch of `Gethe/wow-ui-source`, client build
1.60.1 (71346), and is **not yet checked in the game** unless tagged [game].

## 1. The cog button by the X

**Placement.** The X is `UIPanelCloseButton` at the window's top right. The cog sits immediately to its left, the
same height, vertically centred on it, so the two read as one pair of window controls. Tooltip: "Options".

**Texture.** Blizzard's own menu code uses `Interface\WorldMap\GEAR_64GREY` as its gear button
(`MenuVariants.GearButtonTexture` in `Blizzard_Menu/MenuVariants.lua`) [source]. The atlas `questlog-icon-setting`
is the cog on Blizzard's `UIPanelIconDropdownButtonTemplate` (`Blizzard_SharedXML/Mainline/SharedUIPanelTemplates.xml`)
[source]. Either works; a plain texture file is the simpler choice.

**The pop-up menu.** Build it with the Blizzard menu system (`Blizzard_Menu`, the 11.0 one, present on Forever)
[source]. `MenuUtil.CreateContextMenu(owner, generator)` opens a menu anchored at the owner; the generator fills
it with `CreateTitle`, `CreateCheckbox`, `CreateRadio`, `CreateButton` and `CreateDivider`
(`Blizzard_Menu/11_0_0_MenuImplementationGuide.lua`) [source]. The menu closes itself when its owner hides, so
closing the window closes the menu too [source]. Put the common, quick settings in the menu, and end it with an
**"All options..."** button that opens the AddOns page for anything longer (sliders, text boxes, lists).

```lua
local cog = CreateFrame("Button", nil, frame)
cog:SetSize(20, 20)
cog:SetPoint("RIGHT", frame.CloseButton, "LEFT", 2, 0)
cog:SetNormalTexture([[Interface\WorldMap\GEAR_64GREY]])
cog:SetHighlightTexture([[Interface\WorldMap\GEAR_64GREY]], "ADD")
cog:SetScript("OnEnter", function(self)
	GameTooltip:SetOwner(self, "ANCHOR_TOP"); GameTooltip:SetText("Options"); GameTooltip:Show()
end)
cog:SetScript("OnLeave", GameTooltip_Hide)
cog:SetScript("OnClick", function(self)
	MenuUtil.CreateContextMenu(self, function(owner, root)
		root:CreateTitle("My Addon")
		root:CreateCheckbox("Show minimap button",
			function() return MyAddonDB.showMinimap end,
			function() MyAddonDB.showMinimap = not MyAddonDB.showMinimap; MyAddon.ApplySettings() end)
		root:CreateDivider()
		root:CreateButton("All options...", function() MyAddon.OpenSettings() end)
	end)
end)
```

## 2. The page under Options > AddOns

Forever has the modern settings panel (`Blizzard_Settings_Shared`) [source]. The old `InterfaceOptions_AddCategory`
and `InterfaceOptionsFrame_OpenToCategory` are **not in Forever's UI code at all**, not even in the deprecated
files [source, 1.60.1], so there is no fallback to write: use `Settings` only. Do not copy a fallback from another
game version's addon.

Two ways to fill the page (`Blizzard_Settings_Shared/Blizzard_ImplementationReadme.lua`) [source]:

- **Vertical list**: Blizzard draws the controls. `Settings.RegisterVerticalLayoutCategory(name)`, then a setting
  per option (`Settings.RegisterAddOnSetting`, which writes straight into the saved table, or
  `Settings.RegisterProxySetting` with your own get and set), then `Settings.CreateCheckbox`, `CreateSlider` or
  `CreateDropdown`. Looks like the game's own options and takes little code. Prefer it.
- **Canvas**: your own frame. `Settings.RegisterCanvasLayoutCategory(frame, name)`. The panel calls
  `frame:OnRefresh()` when shown, `frame:OnDefault()` for Defaults and `frame:OnCommit()` on Apply, if defined.

Either way, finish with `Settings.RegisterAddOnCategory(category)`, keep the category, and open it later with
`Settings.OpenToCategory(category:GetID())` [source]. Subpages: `Settings.RegisterVerticalLayoutSubcategory(category,
name)` or the canvas equivalent.

```lua
EventUtil.ContinueOnAddOnLoaded("MyAddon", function()
	MyAddonDB = MyAddonDB or {}
	local category = Settings.RegisterVerticalLayoutCategory("My Addon")
	local s = Settings.RegisterAddOnSetting(category, "MYADDON_SHOW_MINIMAP", "showMinimap", MyAddonDB,
		Settings.VarType.Boolean, "Show minimap button", Settings.Default.True)
	s:SetValueChangedCallback(function() MyAddon.ApplySettings() end)
	Settings.CreateCheckbox(category, s, "Show the addon's button on the minimap.")
	Settings.RegisterAddOnCategory(category)
	MyAddon.settingsCategory = category
end)

function MyAddon.OpenSettings()
	Settings.OpenToCategory(MyAddon.settingsCategory:GetID())
end
```

**A page built from a window the addon already has** (Item Sniper 1.159.0, `ItemSniper.Options` in `ItemSniper.lua`;
[sim], not yet seen in game). When the addon's own settings window exists first, do not write its settings twice:
have each tick box declaration record its label, tooltip, get and set in a list, and build the page from that list
with `Settings.RegisterProxySetting(category, "MYADDON_KEY", Settings.VarType.Boolean, label, default, get, set)` and
`Settings.CreateCheckbox(category, setting, tooltip)`, the section headers from the same list. The cog's pop-up menu
is built from the same list with `root:CreateCheckbox(shortText, isSelected, setSelected)`. The game's list has no
text box control [source: `Blizzard_SettingControls.lua` has checkbox, slider, dropdown and button only], so free-text
and open-ended numbers stay in the addon's window; a `CreateSettingsButtonInitializer(name, buttonText, onClick,
tooltip, true)` added to the layout opens it from the page (the last argument, search tags, is asserted non-nil
[source]). Register the page after `ADDON_LOADED`, when the saved variables are in. A second page of the same addon
goes under the first with `Settings.RegisterVerticalLayoutSubcategory(parent, name)`, with no
`RegisterAddOnCategory` for it: the parent is the AddOns entry [source]. `setting:NotifyUpdate()` makes a proxy
setting's control read the value again after the addon changed it elsewhere [source: `Blizzard_Setting.lua`]. The
page's Defaults button calls `set(default)` on every setting, so give each proxy the addon's own default [source].

**Keeping the two in step.** The pop-up menu reads the saved table each time it opens, so it is always current.
The settings page reads it when shown. If the cog menu changes a value while the page is open, a vertical-list
setting created with `RegisterAddOnSetting` can be told with `setting:SetValue(newValue)` instead of writing the
table directly [source]; a canvas page should refresh in `OnRefresh`.

## Open questions

- `C_SettingsUtil.OpenSettingsPanel`, which `Settings.OpenToCategory` calls, is marked `HasRestrictions` in the API
  documentation [doc]. Whether an addon can open the page in combat, or only from a click, is not tested
  [unverified]. If it fails, open it only from a button click and out of combat.
- Whether the cog atlas and texture above look right at 20x20 on Forever's window art has not been seen in game.
  Item Sniper 1.159.0 draws `Interface\WorldMap\GEAR_64GREY` at 16x16, `TOPRIGHT` -26, -7 of its window, so that
  the gear sits against the X's drawn glyph (the `UIPanelCloseButton` frame is 32x32, its X smaller); its collapse
  button moved one slot left. The first in-game look will say whether 16 px reads well.
- Whether `MenuUtil.CreateContextMenu` from an addon's own button works unchanged on Forever: Item Sniper 1.159.0 is
  the first of the owner's addons to use it (the Enchant feature's right-click menu is a frame of its own). It falls
  back to opening its settings window where `MenuUtil` is missing.
