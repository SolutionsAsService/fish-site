# Critic: Usability (Krug), R1

- Anchor used: Don't Make Me Think (Krug): the five-second test, and "if it looks clickable, make it obvious".
- Observed: landing-1280.png and landing-375.png, plus index.html and salmon-swirl.html source text. Five seconds at both sizes: site named (FISH ICE CREAM, huge h1 plus kicker "A fictional ice cream"). Three flavours named from tile labels (Salmon Swirl, Tuna Ripple, Uni Gold; all six readable). The six tiles are <a class="tile"> links, so the tub is the entry. One tub traced: Salmon Swirl tile, then salmon-swirl.html, which shows "3 fish", "Cursedness 6 out of 10", ingredients, "Pairs badly with: Nori Mint", prev/next (Cod Cream, Tuna Ripple). It touches the ranking on the landing (6th of 6 slots, "most to least cursed") and Nori Mint, its pair. At 375 the poster ends at 652 of 812, inside the fold.

- Findings:
F1 [claim] Passes the five-second test at 1280 and 375: name, joke ("None of them exist") and six flavours are all above the fold.
F2 [defect] Nothing marks the tiles as clickable. No "tap a tub", no arrow, no hover cue in evidence (css has no cursor rule); the poster note says what a tile is, not that it opens. The first action is invisible.
F3 [defect] The tile note ("Each tile is a flavour: ... cursed the site's author finds it out of 10") is a paragraph of needless words; at 375 it fills the space under the tiles.
F4 [defect] The tile's score meter has no number on the tile; the note says "out of 10" but the tile shows only fish counts, so the bar is decoded, not read.
F5 [defect] 13 px tile text at 375 wraps "fish in the tub" over two lines; the tile reads cramped.
F6 [premise] Two "0 fish" tiles are the joke, not a fault; I favour the familiar here and do not object.

- Verdict: OBJECT (on F2 only; F3-F5 are advisory).

- Requested change:
F2: add one short line under the h1 or the note, e.g. "Tap a tub to open it", and a visible hover/focus change on tiles.
F3: cut the note to two sentences: "Tap a tub. Numbers are invented."
F4: print the score on the tile (e.g. "6/10 cursed") or drop the meter.
F5: shorten the label to "3 fish" so it holds one line at 375.
F6: none.
