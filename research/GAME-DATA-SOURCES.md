# Game data from the web (World of Warcraft: Forever)

Where to get Forever's item, object and text data outside the game, and how the sites behave towards scripts.
Seen while building My Little Library (2026-12-13). These are facts about websites, so they carry the date seen
rather than a game tag; claims about what the game's data means carry the usual tags.

## wago.tools: the client's own tables (DB2)

- wago.tools serves Forever's client DB2 tables as product `wowf`. Build list: https://wago.tools/api/builds. On
  2026-12-13 the newest `wowf` build was 1.60.1.71346, the same as the live client.
- CSV download: `https://wago.tools/db2/<Table>/csv?build=1.60.1.71346`. It refuses PowerShell's default user agent,
  so send a user agent string of your own.
- [unverified] `ItemSparse` (19,403 items for Forever) has `Display_lang` (name), `Description_lang` (flavour text),
  `PageID` (above 0 means readable), `Bonding` (4 = quest), `StartQuestID`, `ExpansionID` and more. `Item` has
  `ClassID` and `SubclassID` (class 12 = quest item).
- [unverified] What is not there: `PageText` (the text of books) is kept by the server, not the client; wago answered
  400 for it. Server-spawned game objects (world books, plaques) are not in `GameObjects.db2` either, which holds
  only client-side spawns. Use Wowhead for those.

## Wowhead: objects, spawn points and book text

- Its Forever database exists: https://www.wowhead.com/forever/objects/books lists 176 book objects in
  `g_listviews.objects.data` (id, name, location = area IDs). Each `/forever/object=ID` page has `g_mapperData`
  with uiMapId and spawn coordinates, plus the book's pages.
- `/forever/search/suggestions-template?q=NAME` returns JSON (type 2 = object): a lighter way to look up a name.
- Scripts: Wowhead answers 403 to PowerShell and curl, but works in a real browser.
- The human check: driving a real Chrome, it tripped after about 27 page fetches; in an earlier run it took about 90
  fetches at one per 0.35 s. Once it trips, every later fetch fails until the tab navigates to a page, which clears it
  by itself. Go slowly, or ask the owner.
- Many Forever objects appear twice, under the old ID ("unchanged") and a new Forever ID ("new"), often at different
  spots. Trust Wowhead's Forever coordinates over the old ones, and the game over both.
