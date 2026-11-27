Seat: Critic: Craft (Bringhurst), R4

- Anchor used: The Elements of Typographic Style. The apostrophe is a closing single quote (6.0), and a text keeps one convention for figures.
- Observed: grep for the straight apostrophe finds 0 in index, about, uni-gold and site.css; 8 typographic marks in index.html, 1 in uni-gold.html. about.html now states the figure rule once (line 49). og.png (opened): all six tub labels sit on one line at an even size, with no wrap.
- Findings:
F1 Straight apostrophes [defect]: resolved.
F2 Og label wrap [defect]: resolved.
F3 Mixed figure forms [defect]: resolved in the body. Scores are digits ("10 out of 10", "scores 3") and counts are words, as about.html says.
F4 Residual [defect, minor]: index.html lines 7, 16 and 23 (meta description, og:description, JSON-LD) read "six invented flavours, 6 fish between them". That is two forms in one sentence, and the body says "six fish". The stated rule keeps digits for the stats only. Share previews show this sentence.
F5 Cod Cream's "flavour 6 of 6: 2 fish in the tub" is a stats line, so digits are legitimate [claim].
- Verdict: PASS. The three R3 objections are met. F4 is a one-word fix but does not block.
- Requested change: F1-F3 none. F4: change "6 fish" to "six fish" in the three description strings.
- Not covered: interaction and motion.
