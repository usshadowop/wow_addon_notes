# Readable text and world map pins (World of Warcraft: Forever)

Findings from building My Little Library (2026-12-13). Tags as in the README. The client build these were seen on
is in the quick start, section 1.

## Readable text: books, plaques, stones, notes (ItemText)

- [doc] Events (`ItemTextDocumentation.lua`, forever branch): `ITEM_TEXT_BEGIN`, `ITEM_TEXT_READY`,
  `ITEM_TEXT_CLOSED`, `ITEM_TEXT_TRANSLATION(delay)`.
- [source] `ItemTextFrame.lua` (`Blizzard_UIPanels_Game/Mainline`): at BEGIN the title is `ItemTextGetItem()` and
  the look is `ItemTextGetMaterial()` (nil means "Parchment"; "Stone", "Marble", "Bronze", "Silver",
  "ParchmentLarge" exist). Each page arrives as READY: `ItemTextGetText()`, `ItemTextGetPage()`,
  `ItemTextHasNextPage()`, `ItemTextNextPage()` / `ItemTextPrevPage()` (each brings another READY),
  `ItemTextGetCreator()` (non-nil for a player-written letter), `ItemTextIsFullPage()`.
- [source] The same events fire for a world object (a book on a table, a plaque) and for a readable item in the
  bags. Nothing in them says which one it was. A way round it: look in the bags for an item with the same name
  (My Little Library does this).
- [unverified] An addon can turn the pages itself to keep the whole text, then turn back to page one, without
  upsetting the player's view.
- [source] Text may be plain or simple HTML (`<HTML><BODY><P>`). Strip the tags to show it in a FontString.

## World map pins (MapCanvas)

- [source] Forever's world map is the modern MapCanvas one. Its toc loads `Camelot/...` files with
  `[AllowLoadGameType camelot]`: camelot is Forever's game type in Blizzard's toc directives.
- [source] Add markers with a data provider: `local p = CreateFromMixins(MapCanvasDataProviderMixin)`, define
  `p:RemoveAllData()` and `p:RefreshAllData()`, then `WorldMapFrame:AddDataProvider(p)`. RefreshAllData runs on
  every map change and every time the map is shown. `self:GetMap():GetMapID()` is the map shown.
- [source] Pins: `map:AcquirePin("TemplateName", ...)` makes the pool from an XML virtual frame. The extra
  arguments go to `pin:OnAcquired(...)`. AcquirePin calls `pin:OnLoad()` itself for a new pin, so do not also give
  the XML template an OnLoad script, or it runs twice. It wires OnEnter/OnLeave to
  `pin:OnMouseEnter`/`OnMouseLeave` (and asserts the template has no OnEnter/OnLeave of its own), and a click to
  `pin:OnMouseClickAction(button)`. Right clicks pass through (zoom out).
- [source] `pin:SetPosition(x, y)` takes 0..1 map coordinates. `"PIN_FRAME_LEVEL_AREA_POI"` is a frame level the
  world map defines. `pin:SetScalingLimits(1, 1.0, 1.4)` keeps pins a steady size when zooming.
- Way of working: define the pin mixin early as a plain global table, and copy `MapCanvasPinMixin` into it once
  the map code has loaded. Then the addon never depends on load order.
- [doc] `C_Map` on Forever has `GetMapInfo` (name, mapType, parentMapID), `GetMapChildrenInfo`,
  `GetMapRectOnMap(child, parent)` (where a zone lies on its continent: minX, maxX, minY, maxY),
  `GetBestMapForUnit`, `GetPlayerMapPosition`, `CanSetUserWaypointOnMap` /
  `SetUserWaypoint(UiMapPoint.CreateFromCoordinates(map, x, y))`. Walking parentMapID gives zone > continent >
  world. `Enum.UIMapType`: Cosmic 0, World 1, Continent 2, Zone 3, Dungeon 4, Micro 5, Orphan 6.
- [unverified] uiMapIDs for the old zones are the familiar numbers (Elwynn 1429, Stormwind 1453, Kalimdor 1414,
  Eastern Kingdoms 1415): Wowhead's Forever pages use these. Forever's new zones have their own (Riverglades 2548).

## Getting game data from the web

- [game, 2026-12-13] Wowhead answers 403 to scripts (PowerShell, curl) but works in a real browser. Its Forever
  database exists: https://www.wowhead.com/forever/objects/books lists 176 book objects in
  `g_listviews.objects.data` (id, name, location = area IDs). Each `/forever/object=ID` page has `g_mapperData`
  with uiMapId and spawn coordinates, plus the book's pages. After about 90 page fetches in a row (one per 0.35 s),
  Wowhead switches to a human check and every later fetch fails. Go slower, or ask the owner.
- Many Forever objects appear twice on Wowhead, under the old ID ("unchanged") and a new Forever ID ("new"), often
  at different spots. Trust Wowhead's Forever coordinates over the old ones, and the game over both.
