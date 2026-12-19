# Wallpaper philosophy

Conduit carries one value from one place to another, and every widget shows a value that has to be read.
The wallpaper is the one place where nothing is read, so it is **ground**, not content.

1. **Ground, not content.** No numerals, text or data. (An early wallpaper showed "12:48": an arbitrary time that looked like data and meant nothing.)
2. **One wallpaper, one rule.** Each picture shows one rule of the language, and is named after it.
3. **Red is at most one dot, and only means fault.** No decorative red.
4. **Dots on the grid, nothing else.** Pitch 48 px, or 24 px (half of it) for the paintings. Motion is frozen at a whole tick, never between two.
5. **Quiet under windows.** Low contrast, the middle and bottom stay calm; windows cover it most of the time.

| File | Rule it shows |
|---|---|
| `1-line` (earlier set) | A value over time: a latency line, the big dot at the edge is "now". |
| `2-conduit` (earlier set) | The name: walls narrow to a throat, one value runs through. |
| `3-fault` | Red only means fault: a calm field, one red dot, a ripple around it. |
| `4-morph` (earlier set) | Dots change in whole ticks: the shield goes from off to on, frozen with two of its four centre dots lit. |

`tools/gen_wallpapers.py <dir>` writes the SVGs; rasterise with `magick -density 96 X.svg -quality 92 X.jpg` (3840 x 2160).

## Paintings

A dot can also be paint. The paintings are halftones: **the area of a dot is the light at that place**, the way a newspaper picture works.
One ink, one ground, no red. The lower third of each is left dark on purpose, because that is where windows sit.

| File | Picture |
|---|---|
| `1-moon` | A full moon over hills that get darker as they come closer. |
| `2-tide` | A night sea; the moon's reflection broken into dashes, waves crowding towards the horizon. |
| `3-ridges` | Six ridges in mist: the far ones pale, the near ones lost in the dark. |
| `5-city` | A city in haze: pale far towers with a few lit windows, one black row of towers in front. |
| `4-fault` | Not a painting: the rule "red only means fault" (one red dot in a calm field). |

`tools/gen_paintings.py <dir>` writes the paintings (moon, tide, ridges, city), `tools/gen_wallpapers.py <dir>` the earlier rule pictures (line, conduit, fault, morph).
