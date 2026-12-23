#!/usr/bin/env bash
# Check that a logo PNG is really transparent, trim it, and write the sizes you need.
#
#   scripts/finish_logo.sh downloaded.png out/logo
#
# Writes out/logo-1024.png, -512, -256, -64, -32 and out/logo-preview.png, which
# shows each size on white and on GitHub's dark background. Needs ImageMagick.
set -euo pipefail

src=${1:?source PNG}
out=${2:?output prefix, for example out/logo}
mkdir -p "$(dirname "$out")"

# A drawn checkerboard or a white fill has alpha, but every corner is opaque.
corners=$(magick "$src" -alpha set -channel A -separate \
  -format '%[fx:max(max(p{0,0},p{w-1,0}),max(p{0,h-1},p{w-1,h-1}))]' info:)
if ! awk -v a="$corners" 'BEGIN { exit !(a < 0.05) }'; then
  echo "finish_logo: the background is not transparent (corner alpha $corners). Remove it first." >&2
  exit 1
fi

work=$(mktemp -d "${TMPDIR:-/tmp}/finish-logo.XXXXXX")
trap 'rm -rf "$work"' EXIT

# Clear almost invisible leftovers so that they don't defeat the trim.
magick "$src" -channel A -level 4%,100% +channel -background none -trim +repage "$work/trim.png"
side=$(magick "$work/trim.png" -format '%[fx:int(max(w,h)*1.12)]' info:)
[ "$side" -ge 1024 ] || echo "finish_logo: the artwork is only ${side}px, so the 1024 px file is enlarged" >&2
magick "$work/trim.png" -background none -gravity center -extent "${side}x${side}" "$work/square.png"

for px in 1024 512 256 64 32; do
  magick "$work/square.png" -filter Lanczos -resize "${px}x${px}" "$out-$px.png"
done

for bg in '#ffffff' '#0d1117'; do
  magick -size 440x280 "xc:$bg" \
    "$out-256.png" -geometry +12+12 -composite \
    "$out-64.png" -geometry +288+108 -composite \
    "$out-32.png" -geometry +376+124 -composite "$work/bg-${bg#\#}.png"
done
magick "$work/bg-ffffff.png" "$work/bg-0d1117.png" -append "$out-preview.png"
echo "$out-preview.png"
