#!/bin/bash
# Install the Conduit Dot theme, app icon set, folder icon theme and the hook that keeps them.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy"
mkdir -p "$cfg/themes/conduit-dot" "$cfg/icons/conduit-dot" "$cfg/hooks/theme-set.d" "$HOME/.local/share/icons/ConduitDot"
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
