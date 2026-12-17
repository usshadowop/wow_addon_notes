--[[
	Pause.lua  -  the off switch (research/OFF-SWITCH.md in usshadowop/wow_addon_notes). Drop this file into the
	addon, list it in the .toc right after the file that creates the addon's global table, and replace:
	  MyAddon      the addon's global table      MyAddonDB   its saved settings table
	  "/myaddon"   its slash command             MyAddon.Settings.Toggle()  whatever opens its settings window
	Then the sweep this file cannot do for you: the first line of every OnEvent handler, OnUpdate handler,
	hooksecurefunc body and binding function in the addon becomes
	  if MyAddon.paused then return end                                       -- (or, where the handler sees the event)
	  if MyAddon.paused and not MyAddon.PAUSE_OK[event] then return end
	and a handler that must keep running gets a "-- (pause-exempt: why)" comment instead. Add the option (first
	section "Pause", box "Pause <Addon>") where the addon declares its other options, with get = function() return
	MyAddonDB.paused end and set = function(v) MyAddon.SetPaused(v) end. Make the main window's Show and the minimap
	button's left click open the settings while paused, and the slash command refuse every word but pause, settings,
	help and version (a bare command opens the settings). Keep the test (OFF-SWITCH.md, step 6).
]]

local A = MyAddon

A.paused = false
-- events a paused addon still takes: loading and saving, and the game saying a window closed
A.PAUSE_OK = { ADDON_LOADED = true, PLAYER_LOGIN = true, PLAYER_ENTERING_WORLD = true, PLAYER_LOGOUT = true,
	AUCTION_HOUSE_CLOSED = true, MERCHANT_CLOSED = true, MAIL_CLOSED = true, BANKFRAME_CLOSED = true, TRADE_SKILL_CLOSE = true }

-- every top-level window of the addon but the settings window: fill in the names, or keep a list as they are made
A.PAUSE_WINDOWS = { "MyAddonFrame" }
local function Windows()
	local list = {}
	for _, name in ipairs(A.PAUSE_WINDOWS) do if _G[name] then list[#list + 1] = _G[name] end end
	return list
end

local held = {} -- open when the pause began, opened again when it ends
function A.SetPaused(on, quiet)
	on = on and true or false
	if MyAddonDB then MyAddonDB.paused = on end
	if A.paused == on then return end
	A.paused = on
	if on then
		if A.Stop then A.Stop(true) end -- whatever the addon does to stop what it is in the middle of
		held = {}
		for _, f in ipairs(Windows()) do if f:IsShown() then held[#held + 1] = f; f:Hide() end end
		if not quiet then print("|cffffd100MyAddon|r paused: nothing runs and no window opens until Pause is unticked (the settings, or /myaddon pause off).") end
	else
		for _, f in ipairs(held) do f:Show() end
		held = {}
		if not quiet then print("|cffffd100MyAddon|r resumed.") end
	end
	if A.Settings and A.Settings.Refresh then A.Settings.Refresh() end -- the boxes in both places show the new value
end

local ev = CreateFrame("Frame")
ev:RegisterEvent("ADDON_LOADED")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:SetScript("OnEvent", function(_, event, name) -- (pause-exempt: this is the switch)
	if event == "ADDON_LOADED" then
		if name == "MyAddon" and MyAddonDB then A.paused = MyAddonDB.paused and true or false end
	elseif A.paused then
		for _, f in ipairs(Windows()) do if f:IsShown() then f:Hide() end end
		print("|cffffd100MyAddon|r is paused: nothing runs until Pause is unticked (the minimap button opens the settings; /myaddon pause off).")
	end
end)

-- the slash word: call this from the addon's command for "pause"
function A.PauseCommand(rest)
	local a = (rest or ""):lower():match("^%s*(%S*)")
	if a == "on" then A.SetPaused(true)
	elseif a == "off" then A.SetPaused(false)
	elseif a == "" then A.SetPaused(not A.paused)
	else print("/myaddon pause [on | off] (now " .. (A.paused and "paused" or "running") .. ")") end
end
