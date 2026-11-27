# Fish Ice Cream: carry-forward ledger

Facts this run established by measurement. Read before any later run on this project.

| Fact | How it was measured | Move it changed |
|---|---|---|
| A palette checked only against the page ground still fails on the surfaces it is drawn on: tuna red passed 3:1 on the ground, failed at 2.99:1 on its own tinted page and 2.94:1 on the tile (#0E3045). The build now checks every hue on the ground, hero, tile and page wash. | `_src/build.py` palette check; `tools/measure.py --preset contrast` | M3 |
| Small text in a hue fails even when the hue passes as a mark: the 13 px kicker in tuna red on its wash measured 3.68:1 (needs 4.5:1). Set small text in ink and carry the hue in a square marker. | `tools/measure.py --preset contrast` at 390 | M3 |
| Cream on cream disappears: the cod (#EEE6D6) on the scoop (#F3EEE2) read as nothing until every drawn object got a 2.2 px outline in the ground colour. | screenshot of cod-cream at 1280 | M1 |
| `check_floor.py` counts a link under 44 px even inside a sentence; links in prose were moved onto their own line as block targets (`.src`). A `p` over 60 characters under 15 px also fails (`body.n`): the poster note was 14 px. | `check_floor.py`, `tools/measure.py --preset mobile` | M4, M6 |
| Landing poster geometry: six tiles in 3 x 2 on a phone end at 633 px of 812 with tile text at 14 px; in one row of six on desktop they end at 582 of 800. A tile height that reserved two lines for names left a visible gap under one-line names. | Playwright bounding boxes at 375 x 812 and 1280 x 800 | M2 |
| A fact needs the sentence that says it, not one that implies it: "uni" was first seen only in "high quality uni" (an implication); the fixed wording waited for "In Japan, sea urchin is known as uni". Likewise "dried" and "seaweed" were not in the Nori quote. | `curl` of the raw Wikipedia text; Debord R1/R3 | M4 |
| The Wikipedia REST API answered "too many requests" from this environment; the article HTML page with a descriptive User-Agent worked. | `curl` responses | M4 |
| A seat can be wrong about a fact: Bringhurst R2 called the cod screenshot stale when it already showed the current text; Debord R1 asked for a quote that was in an agent's report. Test an objection's premise first (OVERRULE with the measurement). | R1/R2 resolutions | M6 |
| `text-wrap: balance` on the lede removed the orphan "it." at 375; at 1280 the break "seafood / in it" splits a phrase. | landing screenshots | M6 |
| System-ui at weight 900 varies by device (some faces drop to 700 or synthesise bold); not measured on another platform. | Bringhurst R2 F7, not reproduced | M6 |
| One scoop-and-topper on one vessel reads as a palette swap even with six toppers and six hues; a different vessel per item (tub, cone, bowl, jar, roll, tin) is what made the six read as six objects (Shklovsky R5 object, R6 pass; Johnson R5 "told apart at a glance"). | panel/R5, panel/R6 | M7 |
| A decorative stamp placed absolute at the top right overlaps the h1 below about 700 px; keep it in the flow on phones (the measured overlap was at 375). | screenshot at 375 | M7 |
| An illustration that must "break the frame" needs a clear overshoot (about 40 px on phones, 64 px on desktop); a tail touching the border reads as overflow. | Johnson R5 F4, re-taken screenshots | M7 |

