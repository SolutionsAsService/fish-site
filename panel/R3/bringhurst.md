# Critic: Craft (Bringhurst), R3

- Anchor used: Bringhurst, The Elements of Typographic Style: capitals are letterspaced, never tightened (ch. 2); use typographic quotes and one consistent figure convention (ch. 5, 6).
- Observed: site.css h1 letter-spacing 0; kicker .14em caps; landing-1280/375, cod-cream-1280, og.png; index.html and cod-cream.html source.

Answered: capitals tracking (h1 now 0; small caps tracked open; large figures still -.02em, tolerable). Og margins (one 64 px left, stamp aligns right edge). Lede orphans ("in it." no longer alone at 375; balance works). Tile name gap (gone). Figure forms partly: "6/10 cursed" is now uniform across tiles.

Findings:
F1 [defect] Apostrophes are straight ('), 0 curly in index.html; "site's", "author's" print as typewriter marks. Use U+2019.
F2 [defect] Figure forms still mixed: tiles "6/10", prose "10 out of 10", "Nori Mint scores 3" (digit) beside "Six flavours" (word) and "two cod" beside "2 whole". Pick one rule: digits for measures, words for counts under ten, and say it once.
F3 [defect] og.png: "Salmon Swirl" breaks to two lines while its five siblings take one; the labels are not on a shared baseline rhythm. Reduce size a step or widen the tiles.
F4 [premise] Lede breaks "seafood / in it", splitting a phrase at 1280; cosmetic.

Verdict: OBJECT (narrowly; F1 is a one-line fix)
Requested change: F1 convert quotes in build; F2 settle convention; F3 refit og labels; F4 none.
