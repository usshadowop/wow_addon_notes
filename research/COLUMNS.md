# Show and hide columns (S34)

The owner, 2027-01-01: every auction house addon lets him show and hide the columns of its lists. `templates/Columns.lua` does
it for any list; `templates/columns_tests.lua` checks every column of every list. Both are copied as they are into each
addon (`<Addon>/Columns.lua`, `tests/columns_tests.lua`). Change them here, then copy them to every addon.

Everything below is [sim]: built in seven addons, not yet seen in game.

## What the player gets

- Three small yellow bars left of a list's headings open a menu (`MenuUtil.CreateContextMenu`) with a tick per column and "Show
  all columns". A right-click on a heading opens the same menu.
- The item name always shows and takes the room of what is hidden: no gap, and the buttons on the right stay put.
- Each list, and each tab of a list with tabs, keeps its own choice, in the addon's saved settings (`db.columns`). Nothing is
  hidden to start with.
- `/<cmd> columns` says what is hidden, `/<cmd> columns reset` shows everything.
- Hiding only hides. Sorting, prices, buying, posting and ticks work as before.

## Putting it in an addon

1. Copy `Columns.lua`; list it in the `.toc` before the files that build lists. It puts itself in the addon's private table:
   `local _, ns = ...`, then `ns.Columns`.
2. Where the saved settings are ready (`ADDON_LOADED`):
   ```lua
   ns.Columns.store = function() return db.columns end -- db.columns = db.columns or {} before this
   ns.Columns.Load()
   ```
3. After a list's headings are made:
   ```lua
   local columns = ns.Columns.New({ id = "stock", name = "Stock", win = win, y = ROWS_Y + 16, cols = COLS })
   columns:Head(heads) -- { [column key] = the heading, or { text, button } }
   ```
   `cols` is the list's own table: `key`, `title` / `label` / `text`, `x`, `w` / `width`. Each row, once, when it is made:
   `columns:Row(row.cells)`, by the same keys. A button that belongs in a column goes with its cell: `paid = { cell, button }`.
4. The slash command: `elseif cmd == "columns" then ns.Columns.Slash(rest, Print)`. (A `Print` that formats needs `"%s"`.)
5. Tests: run `columns_tests.lua` last, when the lists have drawn rows and no window is minimized (its head says how).

Other options (each explained in the file's head): `labels` for blank or changing headings; `flex` for the column that takes the
room when it is not the first; `viewCols` and `t:SetView(view)` for tabs; `extra` with `fixed = true` for a column at the right
edge; `chain` for cells anchored to each other; `layout` for a list that lays itself out; `redraw` and `t.grow` for a list that
sets its widths as it draws.

## Good to know

- **Nothing runs when a list repaints.** A hidden cell is given to a frame that is never shown (`SetParent`), so the list's own
  `SetText`, `Show` and `Hide` go on and show nothing. Item Sniper's speed bench shows no change.
- **Give every cell one anchor and a width.** Only then can it move or widen. A text with no width of its own answers
  `GetWidth` with the width of its text, so the name's heading needs a width.
- **Anchor cells to the row, not to each other**, or use `chain`.
- A protected button is not moved in combat; it is laid out when combat ends.
- A list built before `Columns.lua` loads (Item Sniper's main file has to be first) leaves its specs in a table that a
  later file turns into lists: `ListColumns.lua` there.
- A new column in an addon needs nothing more: it is in the menu because it is in `COLS`.
- **Left out on purpose:** pick lists and pop-ups with two or three parts (saved layouts, a merge question).
