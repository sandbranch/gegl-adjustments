# Test photos

`fetch.py` downloads the photos that `tests/gui/shots.sh` opens for the
screenshots in docs/, from Wikimedia Commons, as 1920 pixel wide
renditions. All are CC0 (the license was read on each photo's Commons
page; `manifest.json` has author, license and page). They stay out of
git to keep the repository small; `fetch.py` makes the same set
anywhere.

    tests/images/fetch.py

| File | What | Author | License |
|---|---|---|---|
| blue-mesa.jpg | [Blue Mesa Landscape](https://commons.wikimedia.org/wiki/File:Blue_Mesa_Landscape.jpg) | Mshuang2 | CC0 |
| kirkgate-market.jpg | [Kirkgate Market 02](https://commons.wikimedia.org/wiki/File:Kirkgate_Market_02.jpg) | Immanuel Giel | CC0 |
| lake-sunset.jpg | [A lake at sunset with silhouette](https://commons.wikimedia.org/wiki/File:A_lake_at_sunset_with_silhouette.jpg) | Geodeakgol | CC0 |
| karakul-lake.jpg | [Karakul lake](https://commons.wikimedia.org/wiki/File:Gutman_Karakul_lake.jpg) | Caroline Gutman | CC0 (Unsplash, 2013) |

Without them the GUI test draws a picture of its own. No other photos
are used by the tests, and the user's own photos never.
