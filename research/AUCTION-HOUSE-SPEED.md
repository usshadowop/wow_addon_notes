# Auction house speed research (World of Warcraft: Forever)

What was found when Item Sniper went looking for ways to buy faster at the auction house. The detail that only
matters to Item Sniper (its commands, its scan, its settings) stays in that repository's README ("How fast it is,
and why it cannot be faster"). What is here holds for any addon that talks to `C_AuctionHouse`.

Tags as in `WOW-ADDON-QUICKSTART.md`: **[doc]** Blizzard's API documentation, **[source]** Blizzard's UI code for
this client, **[game]** measured in the game with traces, **[sim]** shown only by the fake client,
**[unverified]** believed but not proven on a live server.

## How the research was done

A deep pass over Blizzard's UI source for this build (the `forever` branch of `Gethe/wow-ui-source`), auxForever's
notes, and other snipers' code (Point Blank Sniper, AnS, Auctionator, AuctionFaster, TSM), with every finding then
checked by an independent verifier against the primary sources: 45 findings kept, of which 16 confirmed, 20 likely
and 9 only settleable on a live server. Everything was checked on one client build (1.60.1); check a new build's UI
source before relying on a detail.

## Findings

- **One lever: batching. [doc, game]** `SearchForItemKeys` takes up to 100 keys for one throttle slot. That is how
  Point Blank Sniper's Keys mode works, and it ships a Forever `.toc`. N items checked per request instead of one.
  **[unverified]** Another author reports the first answer may carry zero quantities; handle it by asking again.
- **The throttle is one shared gate [game]** for every auction house message: searches, posting, cancelling,
  your auctions, and the commodity purchase request itself. Mixing message types gains nothing.
- **No server event carries other players' new listings unsolicited.** Seeing a new listing always costs one
  request.
- **`SendSearchQuery` on a key the client already holds may answer from cache [source]**, so `Refresh*`
  (`RefreshCommoditySearchResults`, `RefreshItemSearchResults`) is the only correct polling primitive.
- **The request budget [game]** (five traces, 3,000 requests): each request costs one and one comes back per
  second. With some left, the next request may go about 0.5 s after the answer. With the budget empty, that wait is
  1.0 s two times in three, so exactly one request per second gets through. A purchase request waits the same way,
  so with an empty budget its quote comes about half a second later. Pace routine scanning to about one request per
  second and keep a reserve for what cannot wait.
  How sure each part is: the pace once empty (120 requests in 120 s in every stretch) and the two waits (about
  0.5 s and 1.0 s after an answer) are **[game]**. The SIZE of the budget is about 220 to 250 **[game]** (the third run
  below, the only one from a known-full start). One earlier session ran 149 requests before slowing, which with one back a second is
  about 50; Item Sniper assumes 75 and lowers its estimate from the waits it sees, with 48 as the lowest it will
  go, so a saved 48 is that floor, not a reading. That one comes back per second is read off the pace when empty,
  not from a rest. No published number exists for either: the only figure Blizzard gives is the API file's
  "Search queries are restricted to 100 calls per minute" **[doc]**, which fits the fast pace (a request every
  0.6 s), not the budget. Snipe Lite's `/sl budget test` (in the item_sniper repository, `SnipeLite/`) measures
  size, pace when empty and what a 30 s rest brings back.
  First run **[game, 2026-12-18, build not noted]**, 76 keys in one `SearchForItemKeys` request, started after a
  pause: 345 requests in 274 s (1.26 a second, so a request cycle of 0.79 s, slower than the 0.6 s of a one-item
  refresh) before two long waits came within three requests; then 1.17 a second over 30 s, which is too fast for
  a fully empty budget (few of those waits were long); after 30 s without a request only 23 fast requests in
  16 s. With one back a second the first figure is a size of 71. The last two do not fit a bucket that fills at
  one a second (30 s of rest should bring 30 back), so the refill, or the whole bucket picture, is still open:
  a limit counted over a longer rolling window would also fit.
  Second run **[game, 2026-12-18, build not noted]**, one commodity refreshed with `RefreshCommoditySearchResults`,
  every wait between an answer and `AUCTION_HOUSE_THROTTLED_SYSTEM_READY` kept: 525 requests in 421 s (1.25 a
  second), 30 s of rest, 112 in 91 s, 120 s of rest, 107 in 91 s; 422 waits recorded, all 0.50 to 0.53 s, not one
  long. So 75 requests a minute for seven minutes cost nothing: the game gives back at least 1.25 a second or
  holds well over 100, and November's "one a second once empty" does not describe this pace. The first run's
  slowdown at the same pace was most likely that test's own misreading (an answer that never came is asked again
  after 1 s, which looked like a long wait).
  Third run **[game, 1.60.1, 2026-12-21]**, the full pace at last: 140 to 170 frames a second, 74 keys in one
  `SearchForItemKeys` request, started after hours away from the auction house, every wait kept. 623 requests in
  407 s (1.53 a second; the wait after an answer 0.40 s, the cycle 0.65 s) before the first long wait; from then
  on every wait but a few was 1.00 s and 0.9 to 1.0 requests a second got through. After 30 s of rest: 72 fast
  requests in 50 s, then long waits again. After 120 s of rest: 139 requests in 90 s, not one long wait. One
  picture fits all three and the second run too: **the bucket holds about 220 to 250 requests and 0.9 to 1.0
  comes back a second, at rest as well as while scanning** (623 - 407 = 216 at one a second; 30 s of rest gave
  back 22 to 26; 120 s gave at least the 49 to 56 that run needed; the second run needed only 104 of the bucket).
  So the refill of one a second stands, 1.25 a second does not (Snipe Lite's own count, started at 1.25, had
  lowered itself to 1.00 in real sessions), and the size is three times what was assumed: from full, flat-out
  scanning lasts nearly seven minutes, and every second of rest buys about two seconds of it. The sizes of 50
  and 71 read earlier came from starts that were not full, or from other addons spending the same budget.
  Two side findings **[game]**: `AUCTION_HOUSE_THROTTLED_SYSTEM_READY` came for only about 57% of the requests
  (a loop that polls `IsThrottledMessageSystemReady()` every frame caught the rest), so use both; and the waits
  step by 33 ms, the frame time at 30 frames a second, with a whole request cycle of 0.80 s against 0.65 s:
  a low or background frame rate costs scan pace directly.
  Where the idea comes from **[general, unchecked for Forever]**: Blizzard's hotfix note for the modern auction
  house of 2020-06-16 (retail, patch 8.3 era) says it "implemented a new system that effectively gives each player
  a 'budget' of AH actions per minute", aimed at addons that "run rapid queries to scan the AH" or "buy and relist
  huge quantities of items", with tuning values that were "a starting point". Blizzard gave no numbers, then or
  since. This is what players call the "action and query budget" or the rolling per-minute limit. It says nothing
  the traces above do not: one request back a second is 60 a minute, and the size of the budget has to be measured.
  (Wowhead news 316474 and Icy Veins carry the note.)
- **Cadence [game]** send-to-send about 0.58 to 0.65 s: the answer takes about 0.13 to 0.17 s and the gate reopens
  about 0.4 to 0.5 s after it. The often-quoted 0.4 s is auxForever's measurement, not a Blizzard number; show the
  live request rate in the addon so the player can see what their realm allows.
- **Hardware events [doc, game]:** key press and key release are separate events (a `runOnUp="true"` binding gets
  both); mouse wheel ticks are the highest-rate legitimate input; OS key auto-repeat does not generate repeated
  events; firmware macro repeaters are a Terms of Service risk and are not used or recommended.
- **The commodity confirm step** can fire on the frame the quote arrives, which is the earliest legal point
  (`ConfirmCommoditiesPurchase` is not restricted). The remaining 0.2 to 0.4 s is one server round trip.
- **The quote's unit price is most likely the average [source, unverified].** `COMMODITY_PRICE_UPDATED` delivers
  `updatedUnitPrice` and `updatedTotalPrice`. Blizzard's documentation does not say what the unit price is;
  Blizzard's own buy dialog compares it with total / quantity, so it is most likely the AVERAGE, which says nothing
  about single units (94 at 1c and 6 at 20s average 1s21c). The total is the real guard: require both to be within
  the limit before confirming.
- **Client-side work is negligible** (well under 4% of a cycle). The only free wins were evaluating each server
  answer once instead of two to four times, and keeping the client in the foreground at a high frame rate.
- **An addon can lift the frame-rate cap and lower the graphics itself, but the owner's addons must not (S33) [source: `Blizzard_SettingsDefinitions_Shared/
  Graphics.lua` and `Blizzard_Settings_Shared/Mainline/GraphicsOverrides.lua`, forever branch; [sim] in Item Sniper
  1.182.0, not yet seen in game].** The game's Graphics page is plain `GetCVar` / `SetCVar` on these: the foreground
  cap is the pair `useMaxFPS` (0/1) and `maxFPS` (slider 8 to 200), the background cap `useMaxFPSBk` / `maxFPSBk`;
  the quality slider is `graphicsQuality`, and the page does **not** rely on that CVar alone: its OnGCChanged
  callback sets every child (`graphicsShadowQuality`, `graphicsLiquidDetail`, `graphicsPBRLiquidDetail`,
  `graphicsParticleDensity`, `graphicsSSAO`, `graphicsDepthEffects`, `graphicsComputeEffects`, `graphicsOutlineMode`,
  `graphicsTextureResolution`, `graphicsSpellDensity`, `graphicsProjectedTextures`, `graphicsLightMode`,
  `graphicsViewDistance`, `graphicsEnvironmentDetail`, `graphicsGroundClutter`) to
  `GetGraphicsCVarValueForQualityLevel(child, level, raid)`, with particle density never below 1; a `raidGraphics*`
  twin of each applies inside raids and battlegrounds when `RAIDsettingsEnabled` is on. None of these is protected
  (no hardware event or combat rule), and the client saves CVars itself, so an addon that changes them must save the
  player's values in its own saved table and put them back (after a /reload or a crash too), and leave a value the
  player changed meanwhile alone. Open: whether a child set from an addon applies at once (the page sets them the
  same way and tags them "Apply"), and V-Sync (`vsync`) still holds the frame rate at the monitor's rate.
  Worked example, since removed: `ItemSniper/Graphics.lua` at item_sniper 1.194.1 (commit 33c7f04).
- **Gear only:** after your own buyout the server re-sends that item's results for free
  (`ITEM_SEARCH_RESULTS_UPDATED` with `newAuctionID`); skip your own refresh when that push has already landed.
  Commodities get no such push.
- **Mixed price tiers [game]:** a commodity row can contain your own units alongside other sellers'; the server
  skips yours when you buy, so buy the remainder instead of skipping the whole row.
- **Secret values:** if Forever ever marks auction prices as secret values (section 10 of the quick start), skip
  the comparison and let the server decide, rather than erroring.
- **Partial gold:** if the player's gold does not cover a whole purchase, the server fills what it covers, cheapest
  units first.

**A big cheap stack is taken in pieces by several buyers, so an exact-total purchase loses it.** [game, a 30 s
screen recording of 2026-12-18, read from stills at 10 a second] 53 Runecloth at 1s33c were listed; about 1.3 s
later 16 were left and about 1.5 s after that none. A second lot of 46 lasted about 2 s. A purchase that asks for
the units seen and accepts the quote only at exactly their cost is refused as soon as anyone has taken part of the
stack (the quote then reaches into dearer listings), and the next look comes too late. Accepting a quote whose
*average* is within the price limit keeps the purchase alive at the cost of some units at the ordinary price
(Snipe Lite 0.10.0, "Grab stacks"; [sim] only so far). Single bait units at the same moment were won.

**Where the time goes in a commodity purchase, and why a whole-stack request loses.** [game, Snipe Lite 0.10.0
recording of 2026-12-18, 9 minutes on one item, 294 purchase requests, every step timed] From the press to the
quote: median 0.70 s (0.60 to 0.88; it is the wait for the gate after the look that showed the lot). From the confirm
to COMMODITY_PURCHASE_SUCCEEDED or _FAILED: 0.93 s median (0.82 to 1.5), the same for one unit and for 148. So a
purchase started from a look lands about 1.6 s after the look; one whose quote was itself the look lands 0.9 s
after. Requests for 7 units or more of a cheap stack: 21 sent, none bought. 12 were refused at the quote (the
stack was already smaller, the total higher) and 9 were quoted at exactly the cheap price, confirmed on the same
frame and still failed 0.9 s later (148, 127, 111, 36, 20, 20, 12, 10, 7 units). Single units in the same minutes:
25 bought, 14 failed. The purchase is all or nothing at the quoted total, so a stack that anyone touches between
quote and execution fails whole. Accepting a dearer average at the quote (see above) does not help against that:
3 such quotes taken, 3 failed.

**A blind request for 20 units does land stacks.** [game, Snipe Lite 0.10.0 recording of 2026-12-18, about 24
minutes on one item] Every press asked for 20 units without a look and confirmed on the quote's frame when the
total was within 20 x the price limit: 1,053 requests (one every 0.70 s, the quote 0.63 s after the press), 35
quotes within the price, 19 bought (380 units at 3s17c on average, market near 5s), 16 failed 0.9 s later. In the
same minutes purchases for a lot that a look had shown: 65 sent, 12 bought (61 units). Single cheap units are
passed over this way (their average with 19 ordinary units is over the limit).

**The all-items answer (`SearchForItemKeys`) looks refreshed about every 5 seconds, on one clock for every item.**
[game, 1.60.1; one AH Scanner run of 2026-12-23, 100 items asked for back to back for 9.7 min] 71% of the 1,250
changes fell in the same half second of a 5-second cycle, the same one for most stackable items; lives of cheap
prices came out at 5, 10, 15, 20 s. So a scan of the whole list can show a cheap listing up to about 5 s late, and
asking for the list faster than that mostly gets the same answer. Some rows (gear, a few stackables) also changed
between the ticks. One item's own book does not seem to follow that clock: in 38 changes of Runecloth's rows (Snipe
Lite recording) 18 came within 4 s of the one before. [unverified] whether a scan sent just after the tick plus
looks at single items in between finds more; worth a test.

Second run **[game, 1.60.1; AH Scanner, 2026-12-23 20:40 to 2026-12-24 02:57 UTC, 6.07 h of the 100-item list in 13
lists]**: the clock held in a second session, and it is exactly 5.000 s (the best-fitting period stayed at 5.000 with
no drift over six hours). It governs the **lowest price only**: of 34,157 lowest-price changes 82% came in one
0.75 s window of the cycle. The **total quantity in the same answer does not follow it**: 9,761 total-only changes
were spread over the whole cycle, with a weaker 1 s rhythm. So one answer holds a lowest price up to 5 s old beside
a total that is close to live. Lives of cheap prices (12% or more under the half-hour median; 2,666 of them): 50%
gone at the next refresh, 22% at the second, median 6.0 s, 90% gone within 25 s. The total of a busy stackable moves
by hundreds of units between refreshes (Runecloth: units leaving the total came to about 85 times TradeSkillMaster's
sold per day), so falls in the total are not sales; [unverified] whether that is post-and-cancel churn or a count
that flickers.

**One item's book read beside a list scan [game, 1.60.1; AH Scanner 0.3.0, 2026-12-23 22:00 to 2026-12-24 07:30
local, Runecloth].** `RefreshCommoditySearchResults` brought no rows within 3 s when `SearchForItemKeys` requests
for other items went out between the first search and the refresh (seen on two runs, the only two tries); a full
`SendSearchQuery` for the item each time worked 2,052 times in a row, one every 15.6 s. So an addon that mixes list
scans with single-item reads should not rely on the refresh. Every commodity row carried a numeric `auctionID` and a
`timeLeftSeconds` (97% of new rows showed just under 2, 8 or 24 hours at first sight). The id names a seller's row
at one price, not one auction: 327 of 1,647 rows grew in quantity under the same id. A row that shrinks was bought
in part; a row that vanishes whole between two reads can be a purchase or a cancel. Auction house activity by hour
(lowest prices 12% or more under the half-hour median, 100 busiest items): 350 to 580 an hour from 2 PM to 1 AM
local, 40 to 56 an hour from 4 AM to 7:30 AM; the cheap prices did not last longer at night.

**A cheap listing says another one is coming, for about 5 seconds.** [game, 1.60.1; Snipe Lite recordings of
2026-12-18 to 21, 49 minutes on one commodity (Runecloth), listings at or below its vendor price, six cheapest
rows] 45 times a lot of 1 to 4 cheap units appeared where nothing cheap stood (38 of them a single unit). A
stack of 5 or more followed within 5 s in 15 cases (33%; chance from the plain rate of 1.9 stacks a minute:
14%), every one at exactly the first lot's price, 1.4 to 4.9 s later (median 2.6 s), 7 to 126 units (median 28).
From 5 s on there is nothing left of it: within 45 s 72% against 76% by chance. The same holds after a stack: another within 5 s in 43% of cases
against 14%. Sellers post in bursts; a single cheap unit is the first lot of one in a third of the cases, and
nothing tells it from a lure (no seller names on commodities). So a scan that stays on an item after a
cheap listing is worth about 5 s, not longer, and after a stack as much as after a single unit. Only 16% of the
cheap stacks had such a small lot ahead of them. One item, one realm, a few evenings: check it again on others.

## Not verified in game

- Whether the total listed in a batch answer grows by exactly the size of a new listing and equals the total of
  the detailed search. (Item Sniper's whole-stack guess rests on it.)
- Whether a batch answer for a long list is always complete.
- Whether a post or a purchase request consumes a scan slot.
- Whether a message sent while the gate is closed is queued or dropped.
- Whether several `PlaceBid` calls in one press all go through.
- Whether a gamepad stick held down counts as a continuous hardware event.
- Whether a cancel sent before the game has confirmed the one before always goes through (**[sim]** only).
- Whether the purchase request can be the poll for one focused commodity **[unverified]**: on a press with nothing
  matched, `StartCommoditiesPurchase(itemID, n)` (restricted, so it needs the press), read `COMMODITY_PRICE_UPDATED`,
  confirm on that frame when the total is within the limit, otherwise `CancelCommoditiesPurchase()`. If it works it
  removes the wait between the answer that shows a lot and the purchase request (0.5 s with budget left, 1.0 s
  without, plus the quote's 0.15 s). To settle in a trace: whether a cancelled quote costs one request like a
  search, whether quote after quote is answered at the normal cadence with no error or lock-out, and whether the
  quote is as fresh as a `Refresh*` answer. It sees one item only, so the other watched items go unchecked meanwhile.

Each has a short in-game experiment: send the request in a trace-enabled build, read the trace. When one is
settled, move it up into Findings with the **[game]** tag and name the build.

## Player-facing limits worth knowing

- If an addon reports "loading item data" for an item forever, the client has never seen that item; open it once
  in the auction house browse tab or mouse over it.
- Key bindings use the modern `Bindings.xml` format with `category="ADDONS"`. If a binding does not appear under
  Options > Keybindings > AddOns, bind it from code with `SetBinding`.
