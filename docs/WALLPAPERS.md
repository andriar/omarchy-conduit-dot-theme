# Wallpaper philosophy

Conduit carries one value from one place to another, and every widget shows a value that has to be read.
The wallpaper is the one place where nothing is read, so it is **ground**, not content.

1. **Ground, not content.** No numerals, text or data. (An early wallpaper showed "12:48": an arbitrary time that looked like data and meant nothing.)
2. **One wallpaper, one rule.** Each picture shows one rule of the language, and is named after it.
3. **Red is at most one dot, and only means fault.** No decorative red.
4. **Dots on the 48 px grid, nothing else.** Motion is frozen at a whole tick, never between two.
5. **Quiet under windows.** Low contrast, the middle and bottom stay calm; windows cover it most of the time.

| File | Rule it shows |
|---|---|
| `1-line` | A value over time: a latency line, the big dot at the edge is "now". |
| `2-conduit` | The name: walls narrow to a throat, one value runs through. |
| `3-fault` | Red only means fault: a calm field, one red dot, a ripple around it. |
| `4-morph` | Dots change in whole ticks: the shield goes from off to on, frozen with two of its four centre dots lit. |

`tools/gen_wallpapers.py <dir>` writes the SVGs; rasterise with `magick -density 96 X.svg -quality 92 X.jpg` (3840 x 2160).
