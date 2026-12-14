# Rotated text (a book spine title, a vertical label)

How to turn a `FontString` on its side and still centre it. Seen in game on WoW Forever client 1.60.1, from the
owner's screenshots, while building My Little Library's book spines.

## What does not work

- `FontString:SetRotation(math.pi / 2)` does turn the text [game, 1.60.1].
- A rotated string that **wraps itself** (one `FontString`, several lines) drifts sideways by an amount that changes
  with its line count, so it cannot be centred on a target reliably [game, 1.60.1].

## What works [game, 1.60.1]

1. **Split the text into lines yourself.** Measure word widths on a hidden, unrotated `FontString` in the same font
   (`SetText(word)`, `GetStringWidth()`), and fill each line up to the length available.
2. **One single-line `FontString` per line**, `SetWordWrap(false)`, `SetSize(lineLength, fontSize + 2)`.
3. **Anchor each line by `CENTER`** at evenly spaced x offsets around the target's middle (line `i` of `n` at
   `(i - (n + 1) / 2) * lineSpacing`), then rotate it.
4. **Subtract 4 from each x offset.** Every turned line still draws about 4 UI units to the right of its anchor (4 to
   6 screen pixels at a UI scale of about 1.25), the same for every line, so one fixed correction centres the block.

```lua
local function PlaceSpineLines(parent, lines, fontSize, length, spacing)
	local n = #lines
	for i, text in ipairs(lines) do
		local fs = parent:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
		fs:SetWordWrap(false)
		fs:SetSize(length, fontSize + 2)
		fs:SetText(text)
		fs:SetPoint("CENTER", parent, "CENTER", (i - (n + 1) / 2) * spacing - 4, 0)
		fs:SetRotation(math.pi / 2)
	end
end
```

## How it was measured

A debug overlay drew the target centre, the intended centre of each line and the box each `FontString` reported;
a script measured the drawn text against those marks on the owner's screenshots. That is how the drift and the
fixed 4-unit offset showed up. The same overlay-and-screenshot method is worth repeating on any new rotated layout.

Worked example: My Little Library (from 0.8.8), [`Shelf.lua`](https://github.com/usshadowop/my_little_library/blob/main/MyLittleLibrary/Shelf.lua)
(`SpineTitle`) and [`tools/measure_shelfdebug.py`](https://github.com/usshadowop/my_little_library/blob/main/MyLittleLibrary/tools/measure_shelfdebug.py)
(the measuring script).

## Open questions

- Whether the 4-unit offset changes with the font, the font size or the UI scale has not been tested: it was seen
  with one font at a UI scale of about 1.25 [unverified elsewhere].
- Other angles than `math.pi / 2` have not been tried.
