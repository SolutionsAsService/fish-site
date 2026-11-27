# Critic: Inclusion (Holmes), R1

- Anchor used: Kat Holmes, Mismatch. Exclusion is a mismatch between a person and a design, and it is permanent, temporary or situational. A fix for one extends to many.
- Observed: landing-375.png, index.html, uni-gold.html, cod-cream.html, about.html, css/site.css, evidence.md. I did not run a screen reader, a real phone or forced colours.

R0 objections, what changed:
- Missing picture: fixed. Six inline SVG tubs, decorative on tiles, with descriptive role="img" labels on flavour pages.
- 2.4:1 footer: no failing contrast rows are measured on any page (evidence). Footer text now uses ink and muted.
- Fiction status: fixed. "Fictional. Not for sale. Do not eat." is in the kicker, the poster note and the footer, and about.html opens "Is it real? No."
- Unnamed regions: fixed. Skip link, header, nav "Main", main, labelled sections, footer nav "Flavours".
- Emoji: none seen in the pages I read.

Findings:
- F1 [defect] Tile figures are 13px ("fish in the tub", name at 375). Low-vision and one-handed-in-sun readers get the smallest text on the first screen. Cursedness on tiles is a row of 6px cells to count, with no numeral. The aria-label gives it to a screen reader, but a sighted low-vision reader has no number until the ranking below.
- F2 [defect] Dark scheme only. In bright sun, or for readers with astigmatism, light-on-dark halates, and there is no light option.
- F3 [claim] Allergy line "Contains fish and dairy where it names them" is circular. Allergy readers need a plain "Contains: ..." per flavour. Ingredient lists exist; the stamp sentence hedges them.
- F4 [premise] Non-native English: "churned", "cursedness", "Pairs badly with", "entirely sincere" and "phylum Echinodermata" are unglossed idiom or jargon. "Cursed" is explained once as the author's rating, which helps.
- F5 [claim] Colour-vision: identity is carried by name, shape and text as well as hue. Tiles are safe. This is a strength, and the same fix serves everyone.
- F6 [premise] Not tested: forced-colors, screen reader, real phone. Rules are written, not seen.

Verdict: PASS (conditional; the exclusion that remains is small).

Requested change:
- F1: print the score as a numeral on each tile ("6/10") and raise tile text to 14px or more.
- F2: add a light scheme, or say honestly why not.
- F3: one plain "Contains: fish, dairy" line per flavour.
- F4: swap "churned" for a plainer word, and gloss "cursedness" and "phylum" at first use.
- F6: test with VoiceOver or NVDA and forced colours before calling this done.
