#!/bin/bash
# Install the Conduit Dot theme, app icon set, folder icon theme and the hook that keeps them.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy"
mkdir -p "$cfg/themes/conduit-dot" "$cfg/icons/conduit-dot" "$cfg/hooks/theme-set.d" "$HOME/.local/share/icons/ConduitDot"
# Drop numbered wallpapers (1-name.jpg ...) that this repo no longer ships; wallpapers you added under other names stay.
if [[ -d $cfg/themes/conduit-dot/backgrounds ]]; then
  for old in "$cfg/themes/conduit-dot/backgrounds/"[0-9]*-*; do
    [[ -e $old && ! -e $here/theme/backgrounds/$(basename "$old") ]] && rm -f "$old"
  done
fi
cp -r "$here/theme/." "$cfg/themes/conduit-dot/"
cp -r "$here/icons/." "$cfg/icons/conduit-dot/"
cp -r "$here/icon-theme/." "$HOME/.local/share/icons/ConduitDot/"
install -m 755 "$here/hooks/20-conduit-dot-icons" "$cfg/hooks/theme-set.d/20-conduit-dot-icons"
gtk-update-icon-cache -f -t "$HOME/.local/share/icons/ConduitDot" >/dev/null 2>&1 || true
if [[ ${NO_APPLY:-0} != 1 ]]; then
  omarchy icons set "Conduit Dot"
  omarchy theme set "Conduit Dot"
fi
echo "Conduit Dot installed."
