# Conduit Dot for Omarchy

A black, white and one-red Omarchy theme in the Conduit Dot design language (dot-matrix, filled surfaces, no outlines).

- `theme/` palette (`colors.toml`), `shell.toml` (filled controls, hairline popup frame) and five wallpapers: four dot paintings and one rule (see `docs/WALLPAPERS.md`)
- `icons/` app icon set "Conduit Dot": dot icons on a tile, drawn in the theme colors
- `icon-theme/` XDG icon theme `ConduitDot`: folders, Home, Trash and file types (inherits Adwaita)
- `hooks/` theme-set hook: Omarchy resets the icon theme to Adwaita on every theme switch, this puts ConduitDot back while Conduit Dot is active
- `tools/` generators for the app icons and the folder icons (`python3 tools/gen_apps.py icons`, `python3 tools/gen_places.py`)

Every app gets its own two-letter mark; only system roles (terminal, browser, files, settings) use a pictogram. Cards the shell draws (menu, launcher, tooltip, prompts) share one hairline; the only bright frame is the focused window.

## Install

    ./install.sh

Revert with `omarchy theme set "<other theme>"`. The hook only acts for this theme.

Design system: Conduit Dot.

Design system and installer: omarchy-conduit.
