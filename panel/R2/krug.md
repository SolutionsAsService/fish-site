# Critic: Usability (Krug), R2

- Anchor used: Don't Make Me Think (Krug): the five-second test, and "if it's clickable, it should look clickable".
- Observed: panel/R1/landing-375.png and landing-1280.png (re-taken after the fixes) plus evidence.md. I did not run the live server or a real phone.

Five-second test. Passes. Big "FISH ICE CREAM", "A fictional ice cream", and a lede that says six flavours, none exist, "Tap a tub to open it." I know what it is (a joke) and what to do (pick a tub). At 375 the six tubs and the first score numerals all sit above the fold.

Legibility probe. At 375 the tile name, "3 fish" and "6/10" are plainly readable (14 px, light on dark navy). The segmented meters are small but redundant with the numeral, so fine. The bottom note is dimmer grey but readable. Contrast failures 0 per evidence.

Earlier objection (nothing showed the tiles were clickable): answered by words, not by looks. The lede now tells me. The tiles still carry no arrow, "open" label or button shape, so a skimmer who skips the lede still guesses.

Findings
F1 [defect] Clickability rests on one sentence of body text; tiles themselves show no link signifier. Low severity, since the sentence is right above them.
F2 [defect] At 375 the lede orphans "it." alone on a line.
F3 [claim] "Tap" is wrong on a 1280 desktop; "Open a tub" works on both.
F4 [defect] "6/10" has no label on the tile; "cursed" is only explained in the note below.

Verdict: PASS

Requested change
F1: add a small "Open" chevron or underline on each tile name (optional).
F2: tighten the lede so it ends cleanly, e.g. "Pick a tub."
F3: use "Open a tub".
F4: print "cursed" beside the numeral, e.g. "6/10 cursed".
