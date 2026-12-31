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
- [source, 1.60.1.71619] `ItemSparse` there is partial: 12,610 of the 32,080 items in `Item` have no row, mostly gear (the
  Solid Gold Band, 279845), so an item missing from it can still exist in the game. Wowhead's Forever lists fill the gap:
  `www.wowhead.com/forever/items/armor?filter=7;1;0` (also `weapons`, `containers`) is "has a flavor text", its rows are in
  `g_listviews`, and `nether.wowhead.com/forever/tooltip/item/<id>` gives one item's tooltip as JSON (31 Dec 2026).
- [unverified] Quest-starting items: 560 rows of build 1.60.1.71542's `ItemSparse` have `StartQuestID` set (21 Dec 2026).
  Many written ones have `PageID` 0 and no `Description_lang`, so a filter on pages or flavour text misses them.
  [game] The Damp Note (item 16790, quest 6564) is one: its tooltip says "This Item Begins a Quest", and using it
  opens the quest offer, whose text is the note (Jon's screenshot, 21 Dec 2026, build not noted). Worked example:
  `tools/gen_items.py` in usshadowop/my_little_library.
- `MailTemplate` (114 rows in build 1.60.1.71619) has the text of the letters that quests and events send (`Body_lang`, with `$N`
  for the name and `$B` for a line break), Forever's new ones included. No sender, subject or quest: those are the server's.
  [game] Greatfather Winter's letter reads word for word as row 118 (Jon's screenshot, 26 Dec 2026).
- A client file such as `Blizzard_MailFrame/MailFrame.lua` can be read from wago.tools too: find its ID with
  `/api/files?search=<name>&product=wowf`, then `/api/casc/<ID>?download&version=<build>`.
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
- Whole lists by ID range (23 Dec 2026): `/forever/objects?filter=15:15;2:4;A:B` and
  `/forever/items?filter=151:151;2:4;A:B` list the IDs between A and B, so narrow ranges get past the cap on one list.
  All 5,318 Forever objects were read this way.
- [unverified] An item's status on the Forever pages: "unchanged", "updated" and "new" are taken as seen in Forever;
  "unconfirmed" as not seen yet (many are Season of Discovery leftovers in the client files). It is a warning, not
  proof: the library book The Liminal and the Arcane (220347) reads "unconfirmed" too.
- Human check on 23 Dec 2026: it tripped after about 22 object pages at one per 3.5 s and about 25 at one per 9 s;
  after a wait, opening pages one by one in the tab worked again.
- Warcraft Wiki (warcraft.wiki.gg) refuses nothing in a real browser, and its `api.php` answers a page on another site
  when the query has `origin=*`. It has the text of Forever-only objects such as the Zephras Isle audio crystals.
- WoWDB showed no Forever section (23 Dec 2026).
- Many Forever objects appear twice, under the old ID ("unchanged") and a new Forever ID ("new"), often at different
  spots. Trust Wowhead's Forever coordinates over the old ones, and the game over both.

## The art of a world object (wanted posters, signs)

Seen while adding wanted posters to My Little Library (2026-12-19, build 1.60.1.71542).

- An addon cannot ask the game for a game object's model or texture. Go through the files instead: Wowhead's
  `/forever/object=ID` page carries the object's display ID (`data-mv-display-id`, the "View in 3D" button);
  wago.tools' `GameObjectDisplayInfo` CSV turns the display ID into the model's file ID (`FileDataID`).
- wago.tools serves any client file by ID: `https://wago.tools/api/casc/<fileID>?download`. A model (`.m2`) is a
  chunked file (`MD21`, ..., `TXID`); the `TXID` chunk is a list of 32-bit texture file IDs. `/api/files?search=<id or
  words>` gives file names. It worked from a browser page. A cloud session reaches wago.tools only once the environment's network allowlist
  has it (curl with any browser-like user agent then works; checked 21 Dec 2026).
- Object textures are usually atlases (the poster, its wooden board and the post on one sheet), so an addon shows a
  part of one with `SetTexCoord`. The model's vertices hold the UVs of each part (`vertices` count and offset at
  bytes 60 and 64 after the `MD20` header; 48 bytes per vertex, the first UV at byte 32).
- [unverified] `Texture:SetTexture(fileID)` draws a world texture (not under `Interface\`) in Forever. My Little
  Library 1.2 relies on it for its wanted board
  ([`Shelf.lua`](https://github.com/usshadowop/my_little_library/blob/main/MyLittleLibrary/Shelf.lua), `FillWanted`).
- [unverified] With a quest offer open from an object, `UnitGUID("questnpc")` / `UnitGUID("npc")` reads
  `GameObject-0-<server>-<instance>-<zone>-<objectID>-<spawn>` (it may be secret; see the quick start, section 10).
- Wowhead's human check tripped again after about 10 object pages at one per 2.5 s; one every 7 s got 28 pages through.
  At one per 0.7 s about 40 item pages came through first (31 Dec 2026). Who sells an item is the `sold-by` Listview on
  `/forever/item=<id>`, in the page's source only (fetch it; the live DOM drops it); `location` holds zone ids (Orgrimmar
  1637, Undercity 1497, Thunder Bluff 1638, Stormwind 1519, Ironforge 1537, Darnassus 1657).
