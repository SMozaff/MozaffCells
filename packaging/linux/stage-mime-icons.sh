#!/bin/bash
# Stage the launcher and the app-owned workbook icon without claiming any distro MIME icon paths.
set -euo pipefail
source_icons="$1"
target_icons="$2"
MIME_KEEP="$3"
canonical=application-vnd.openxmlformats-officedocument.spreadsheetml.sheet
mkdir -p "$target_icons"
cp -R "$source_icons/." "$target_icons/"
# Reuse the existing workbook artwork at every provided size, not the launcher artwork.
shopt -s nullglob
workbooks=("$target_icons"/*/mimetypes/"$canonical".{png,svg})
(( ${#workbooks[@]} > 0 )) || { echo "error: workbook icon assets missing" >&2; exit 1; }
for icon in "${workbooks[@]}"; do
  mv -- "$icon" "${icon%/*}/$MIME_KEEP.${icon##*.}"
done
find "$target_icons" -path '*/mimetypes/*' \( -type f -o -type l \) \
  ! -name "$MIME_KEEP.png" ! -name "$MIME_KEEP.svg" -delete
