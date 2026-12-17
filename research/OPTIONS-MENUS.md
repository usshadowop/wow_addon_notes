# Options: the cog button, the addon's settings window and the AddOns settings page

**The owner's standard for every addon.** Each addon offers its options in two places, and both show the same
settings. Every addon's settings include a "Show minimap button" checkbox (on by default), as in the examples
below:

1. **A cog button next to the close X** on the addon's main window. Clicking it opens the **addon's own settings
   window** (the one the addon builds itself) straight away; a second click closes it. Not a drop-down quick menu:
   the owner's call, 13 Dec 2026, after Ench Seller Helper 0.49.0 tried one.
2. **A page in the game's own options**: Game Menu (Escape) > Options > AddOns > the addon's name.

A setting changed in one place shows its new value in the other at once. Both read and write the same saved
variables table. An addon with no main window (a pure background helper) still has the AddOns page, and its
slash command with no arguments opens that page.

This file is general: it says how to build both on this client. What each addon puts in its settings stays in
that addon's repository. Everything below was read on the `forever` branch of `Gethe/wow-ui-source`, client build
1.60.1 (71346), and is **not yet checked in the game** unless tagged [game].

## 1. The cog button by the X

**Placement.** The X is `UIPanelCloseButton` at the window's top right. The cog sits to its left, 16x16,
vertically centred on the X, with a **4 px gap** between the cog and the X's frame so it does not crowd the X (the
owner saw a cog touching the X and asked for room). Any second title-bar button (collapse, help) goes 4 px left of
the cog. The yellow gear does draw in game at 16x16 [game, owner's screenshot 2026-12-14]; the 4 px gap is not yet seen
in game [unverified]. Tooltip: "Options".

**Icon: the owner's yellow gear.** Every addon uses the same icon, `assets/Gear.tga` in this repository: a yellow,
stylized gear, our own drawing (64x64, uncompressed 32-bit TGA with alpha, which the client loads as a texture).
`assets/Gear.png` is a preview and `assets/make_gear.py` redraws it (`python -I make_gear.py Gear.tga`, standard
library only). Copy `Gear.tga` into each addon as `media\Gear.tga`: each addon needs its own copy, because it cannot
count on another addon's folder being installed. Blizzard's grey gear, `Interface\WorldMap\GEAR_64GREY`
(`MenuVariants.GearButtonTexture`) [source], is only a stand-in until the addon has its copy.

**The settings window.** The cog toggles the addon's own settings window: a frame the addon builds, with every
setting (tick boxes, text boxes, sliders), the same ones the AddOns page shows. Escape closes it like the addon's
other windows. A slash command (`/myaddon settings`) may open it too. Its top line shows the addon's version (`C_AddOns.GetAddOnMetadata(ADDON_NAME,
"Version")`); this is the only place the version is shown, never the main window (owner's rule).

(For other menus, such as a right-click menu on a row: the Blizzard menu system, `Blizzard_Menu`, is present on
Forever [source]. `MenuUtil.CreateContextMenu(owner, generator)` opens a menu at the owner; the generator fills it
with `CreateTitle`, `CreateCheckbox`, `CreateRadio`, `CreateButton` and `CreateDivider`
(`Blizzard_Menu/11_0_0_MenuImplementationGuide.lua`); it closes when its owner hides [source]. Not for the cog.)

```lua
local cog = CreateFrame("Button", nil, frame)
cog:SetSize(16, 16)
cog:SetPoint("RIGHT", frame.CloseButton, "LEFT", -4, 0)   -- 4 px gap, on BasicFrameTemplateWithInset [unverified]
cog:SetNormalTexture([[Interface\AddOns\MyAddon\media\Gear]])
cog:SetHighlightTexture([[Interface\AddOns\MyAddon\media\Gear]], "ADD")
cog:GetHighlightTexture():SetAlpha(0.4)
cog:SetScript("OnEnter", function(self)
	GameTooltip:SetOwner(self, "ANCHOR_TOP"); GameTooltip:SetText("Options"); GameTooltip:Show()
end)
cog:SetScript("OnLeave", GameTooltip_Hide)
cog:SetScript("OnClick", function()
	if MyAddon.settingsWindow:IsShown() then MyAddon.settingsWindow:Hide() else MyAddon.settingsWindow:Show() end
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
  `CreateDropdown`. Looks like the game's own options and takes little code, but it cannot put a "?" icon by each
  option, so on its own it does not meet the owner's standard (see "The two must match" below).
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
`Settings.CreateCheckbox(category, setting, tooltip)`, the section headers from the same list. The game's list has no
text box control [source: `Blizzard_SettingControls.lua` has checkbox, slider, dropdown and button only], so free-text
and open-ended numbers stay in the addon's window; a `CreateSettingsButtonInitializer(name, buttonText, onClick,
tooltip, true)` added to the layout opens it from the page (the last argument, search tags, is asserted non-nil
[source]). Register the page after `ADDON_LOADED`, when the saved variables are in. A second page of the same addon
goes under the first with `Settings.RegisterVerticalLayoutSubcategory(parent, name)`, with no
`RegisterAddOnCategory` for it: the parent is the AddOns entry [source]. `setting:NotifyUpdate()` makes a proxy
setting's control read the value again after the addon changed it elsewhere [source: `Blizzard_Setting.lua`]. The
page's Defaults button calls `set(default)` on every setting, so give each proxy the addon's own default [source].

**The two must match (owner's rule).** The AddOns page and the cog's settings window show **the same options, in
the same order, under the same section headings**, and **every option has a "?" help icon** beside it whose
tooltip says in plain words what the option does. A player who learns one knows the other.

- The sure way is one builder for both: a function that takes a parent frame and lays out every section, control
  and "?" icon, called once for the settings window and once for a canvas page,
  `Settings.RegisterCanvasLayoutCategory(frame, name)` [source]. Any change to the options then lands in both.
- A vertical-list page (above) has no place for an icon per option (its controls are Blizzard's: checkbox,
  slider, dropdown, button [source]), which is why the canvas is the recommended way [unverified in game].
- The "?" icon: a 14x14 button right of the option's label, using Blizzard's round help icon
  `Interface\Common\help-i` (used 20+ times in Blizzard's UI [source]; My Little Library 0.7.10 uses it), with `OnEnter` showing a
  `GameTooltip` (title = the option's name, then the explanation, wrapped) and `OnLeave` hiding it. Keep the help
  text in the same list that declares the option, so both places show the same words.
- A new option is added in that one list and appears in both places; never in one only.

Worked example: My Little Library 0.7.10 builds both places from one `BuildControls(parent, x, y)` [sim, not yet
seen in game]. In short:

```lua
local OPTIONS = {   -- one list: order, sections, labels and help text for both places
	{ header = "Display" },
	{ key = "showMinimap", label = "Show minimap button", help = "Shows the addon's button on the minimap." },
}

local function BuildControls(parent, x, y)
	local boxes = {}
	for _, o in ipairs(OPTIONS) do
		if o.header then
			local h = parent:CreateFontString(nil, "ARTWORK", "GameFontNormal")
			h:SetPoint("TOPLEFT", x, y); h:SetText(o.header); y = y - 22
		else
			local cb = CreateFrame("CheckButton", nil, parent, "UICheckButtonTemplate")
			cb:SetPoint("TOPLEFT", x, y); cb.text:SetText(o.label)
			cb:SetScript("OnClick", function(self) MyAddonDB[o.key] = self:GetChecked(); MyAddon.ApplySettings() end)
			local q = CreateFrame("Button", nil, parent)
			q:SetSize(14, 14); q:SetPoint("LEFT", cb.text, "RIGHT", 4, 0)
			q:SetNormalTexture([[Interface\Common\help-i]])
			q:SetScript("OnEnter", function(self)
				GameTooltip:SetOwner(self, "ANCHOR_RIGHT"); GameTooltip:SetText(o.label, 1, 1, 1)
				GameTooltip:AddLine(o.help, nil, nil, nil, true); GameTooltip:Show()
			end)
			q:SetScript("OnLeave", GameTooltip_Hide)
			boxes[o.key] = cb; y = y - 26
		end
	end
	return function()   -- Refresh: read the saved table into the boxes
		for key, cb in pairs(boxes) do cb:SetChecked(MyAddonDB[key]) end
	end
end

-- the cog's settings window: settingsFrame.Refresh = BuildControls(settingsFrame, 16, -40)
local page = CreateFrame("Frame")
page.OnRefresh = BuildControls(page, 16, -16)
page.OnDefault = function() MyAddon.ResetDefaults(); page.OnRefresh() end
local category = Settings.RegisterCanvasLayoutCategory(page, "My Addon")
Settings.RegisterAddOnCategory(category)
```

**Keeping the two in step.** The settings window should read the saved table each time it opens; the AddOns page
reads it when shown. If the window changes a value while the page is open, a vertical-list setting created with
`RegisterAddOnSetting` can be told with `setting:SetValue(newValue)` instead of writing the table directly
[source]; a canvas page should refresh in `OnRefresh`. A canvas page can be the settings window's own controls
built a second time by the same code (Ench Seller Helper's `Settings.lua` does this, [sim]).

## Open questions

- `C_SettingsUtil.OpenSettingsPanel`, which `Settings.OpenToCategory` calls, is marked `HasRestrictions` in the API
  documentation [doc]. Whether an addon can open the page in combat, or only from a click, is not tested
  [unverified]. If it fails, open it only from a button click and out of combat.
- Whether the 4 px gap looks right beside the X on Forever's window art. (Earlier,
  Item Sniper 1.159.0 draws `Interface\WorldMap\GEAR_64GREY` at 16x16, `TOPRIGHT` -26, -7 of its window, so that
  the gear sits against the X's drawn glyph (the `UIPanelCloseButton` frame is 32x32, its X smaller); its collapse
  button moved one slot left.)
- Whether `MenuUtil.CreateContextMenu` from an addon's own button works unchanged on Forever is not seen in game
  [unverified]. (Item Sniper 1.159.0 and Ench Seller Helper 0.49.0 used it for the cog before the owner chose the
  settings window instead.)
