#!/bin/sh
# Makes the Black & White example on this page with the installed GEGL
# operation and the gegl command line: the photo, then three presets.
#   tools/make-examples.sh <folder for downloads>
# Photo, Wikimedia Commons, CC0: Kirkgate Market 02.jpg, Immanuel Giel
set -e
dl=${1:?folder for downloads}
img=$(CDPATH='' cd -- "$(dirname "$0")/.." && pwd)/img
mkdir -p "$dl" "$img"
f="$dl/kirkgate.jpg"
[ -f "$f" ] || curl -sL -o "$f" "https://commons.wikimedia.org/wiki/Special:FilePath/Kirkgate_Market_02.jpg"
gegl "$f" -o "$dl/kg.png" -- gegl:scale-size x=640 y=480 sampler=cubic
for p in default red-filter high-contrast-blue-filter; do
  gegl "$dl/kg.png" -o "$dl/kg-$p.png" -- adj:black-and-white preset=$p
done
python3 -I -c "
import sys
from PIL import Image
d, i = sys.argv[1], sys.argv[2]
ims = [Image.open(d + '/' + n).convert('RGB') for n in
       ('kg.png', 'kg-default.png', 'kg-red-filter.png', 'kg-high-contrast-blue-filter.png')]
w, h = ims[0].size
s = Image.new('RGB', (2 * w + 8, 2 * h + 8), 'white')
for k, im in enumerate(ims):
    s.paste(im, ((k % 2) * (w + 8), (k // 2) * (h + 8)))
s.save(i + '/bw-presets.jpg', quality=90)
" "$dl" "$img"
