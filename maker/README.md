# Reel maker (One Person Wealth)
Black and orange 1080x1920 reels, 8 to 15 seconds, made from a small JSON file each.

    pip install --break-system-packages playwright numpy   # needs ffmpeg, ImageMagick and Chromium
    python3 make.py look NAME      # contact sheet, out/NAME.jpg. Look at it first
    python3 make.py render NAME    # out/NAME.mp4, about 40 seconds each

`specs/NAME.json` = {"caption": "...", "scenes": [...]}. Copy an existing one. Scene keys:
- `d` seconds. `t` headline lines; start a line with `*` for gold. `max` biggest font size. `sub` small line.
- `clip` + `from`: full-screen footage from `footage/` (storm, crash, plane, hero2, exposure, scuttle). Good starts: storm 27.8, crash 34.2, plane 29.5, hero2 11.6, scuttle 1.2, exposure 2.5.
- `box`: a product picture from `img/` with `bw` width and `top`.
- `ask` a prompt that types itself, `ty` seconds to type, `ans` lines that appear after (`*bold*`), `gap` between them.
- `rows`: [label, number, gold?] counts up.

## Rules
- First frame says everything: a number, a question or a challenge. 8 to 14 seconds.
- One idea, one prompt. Put the full prompt in the caption so people can copy it.
- Real numbers only. Never invent earnings, reviews or results. "£0 so far" is the hook until it isn't.
- The games are proof, not the subject. End on: save this, follow for the next number, or link in bio.
- Plain British English, first person, no hype words.
