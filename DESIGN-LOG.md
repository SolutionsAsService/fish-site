# DESIGN-LOG: Fish Ice Cream

Run: DADA, **Adaptive**, **Full** run type, 2026-11-27. Brief (owner): "do a dada run on this joke site, make it our quality standards now." Adaptive because the site serves visitors (MAYA: the advanced pole is a drawn tub with a fish in the scoop; the acceptable pole is a page anyone can read, in plain words, with a clear "not real" label). Full because the inherited artifact was one broken page.

## 1. Traversal Plan

**Tooling inventory.** Graph/workflow tools: none available beyond files; the Frontier is kept in this log as a table. Panel: sub-agent tool, one agent per literary reference, three at a time, verdicts filed to `panel/<round>/<seat>.md`. Panel chosen with `python3 skills/dada/scripts/pick_panel.py --mode adaptive --run-type full --project fish-site` (8 seats: Debord, Shklovsky, Holmes, Mace, Cairo, Krug, Bringhurst, Johnson). Measurement: Playwright (Chromium), `skills/dada/scripts/check_floor.py`, `tools/measure.py`, the site's own `_src/build.py` and `_src/check_figures.py`. Source verification: Wikipedia pages fetched through a web-fetch agent and by `curl`.

**Seed (labels copied from `references/anchor-graph.md`).** Stance: *The Art of Looking Sideways (Alan Fletcher)*. Rules: *Gestalt Principles of Perception (Wertheimer, Koffka, Köhler)*; *The Elements of Typographic Style (Robert Bringhurst)*. Breaker: *Learning from Las Vegas (Venturi, Scott Brown, Izenour)*. Counterpoint by dotted edge (`venturi2 -.-> sullivan`, "decorated shed answers"): *Form Follows Function (Louis Sullivan)*. Chain: Looking Sideways --lateral practice--> (humor as welcome for) MAYA; Looking Sideways <--making strange for-- Art as Technique (Shklovsky seat); Learning from Las Vegas --vernacular lettering parallels--> fella; Learning from Las Vegas -.decorated shed answers.-> Form Follows Function.

**Palette (colour system from the topic).** Source: the natural colours of seafood on a sushi counter (salmon flesh, bluefin tuna, sea urchin / uni, salmon roe / ikura, nori seaweed, cod flesh) on deep-water dark. Hex values (data/flavours.json): salmon #FF8F7A, tuna #E8324B, uni #F6B73C, ikura #FF5B12, nori #2FB57F, cod #EEE6D6; ground #0A2433, hero #061821, tile #0E3045, ink #F3EEE2, muted #A9BCC6, reserved signal (wasabi, "do not eat" only) #C8E83A. Measured on every build: minimum pairwise CIE76 ΔE 34.3 across the six hues plus the signal (rule: 30); every hue at least 3:1 on the ground, hero, tile and its own page wash; ink, muted and signal at least 4.5:1 on every wash. Each flavour page has its own zone ground (its hue at low lightness); the landing hero is the darkest zone. The tuna red was 2.99:1 on its wash, then 2.94:1 on the tile, and was lightened twice (#D81E3C, #E0243F, #E8324B). One dark scheme only; no light scheme (declined, see Frontier).

**Pages (multi-page).** Home (poster of the six flavours), six flavour pages, About (fact from invention, sources, colour source, build), 404. A single page was rejected: the inherited page had nothing to click, and the owner asked for the standard of the other sites.

**Shadw / Vercel.** Root and inner `vercel.json`, `fluid.json` (project `fish-site`, `static_dir` `site`, route `{"pattern":"/","target":"static"}`), root `index.html` redirect, root-anchored `.vercelignore`, absolute `og:image` on `https://fish-site.shadw.app/`. Checked by `_src/build.py`; the build fails if they disagree. Not deployed from this session.

**Initial Frontier** (after R0).
| Candidate | Reached via | From anchor | Status |
|---|---|---|---|
| M1 a picture that exists (drawn, honest alt) | R0 Debord F1/F3, Cairo F1, Krug F1, Holmes F1, Mace F2 | Gestalt Principles of Perception | TAKEN (M1) |
| M2 poster landing that summarises the whole site | landing rule; Shklovsky F1/F4 | Learning from Las Vegas | TAKEN (M2, BREAK) |
| M3 palette from the topic | palette rule; Shklovsky F2/F5 | Art as Technique | TAKEN (M3) |
| M4 more pages and an honest About | Debord F4, Shklovsky F4 | The Art of Looking Sideways | TAKEN (M4) |
| M5 Shadw/Vercel files, absolute og:image, build and figure checks, OG card | Cairo F2/F3 | Form Follows Function (counterpoint, dotted) | TAKEN (M5) |
| M6 fixes from R1/R2 | panel | Elements of Typographic Style | TAKEN (M6, with BREAK escalation) |
| Light colour scheme | Holmes R1 F2 | MAYA | DEFERRED (one measured dark scheme; costs a second palette check) |
| Make the 0-fish tiles visibly empty / break the tile grid | Shklovsky R1 F2 | Art as Technique | DEFERRED (taste; the cod tub is the one wrong object) |
| Fish count quieter than score | Johnson R2 F4 | Gestalt | DEFERRED (taste; both numbers are invented) |
| A real phone, a screen reader, forced-colors rendering | Holmes F6, Mace F4 | Principles of Universal Design | DEFERRED (not available in this environment) |

**Dotted edges (S5).** `venturi2 -.-> sullivan`: applied. The facade is the sign (the tubs are the page) and the form still follows a function: the build refuses a page whose figures, contrast or links are wrong. `bierut -.-> sideways`, `breton -.-> sideways`: not used, declined (no anchor from those was taken).

## 2. Decision Records

### Move M1: a picture that exists (KEEP-THE-RULE)
Depends on: none. Anchors: Stance *The Art of Looking Sideways*; Rule *Gestalt Principles of Perception*; Counterpoint *Form Follows Function* (dotted from the Breaker). Intent: replace the 24 px broken-image strip with six inline-SVG tubs, each a cream scoop with a different seafood stuck in it, outlined in the ground colour so figure separates from ground (the cod, cream on cream, needed this). Formal argument: claim, the joke must be seen not captioned; grounds, R0 findings from five seats that the only picture 404s; warrant, figure/ground (Gestalt). Alternatives rejected: a stock or generated photograph (a photo would claim "real fish on top"; the run cannot source or verify one); a raster PNG (a second asset to keep in step, no alt-from-source). Consequence: every tub is a drawing, and says so ("Drawing, not a photograph"). Fence: a picture's alt must equal what is drawn. Frontier effect: M2, M3. Advanced pole: a fish where the scoop belongs. Acceptable pole: a tub anyone recognises.

### Move M2: the landing is a poster of six tubs (BREAK)
Depends on: M1. Anchors: Breaker *Learning from Las Vegas*; Rule *Gestalt Principles of Perception*; Counterpoint (dotted) *Form Follows Function*. Intent: the landing graphic is one composed figure, a tile per flavour (tub, fish count, score, link), complete in the first viewport. Formal argument: the decorated shed: the sign is the building; the whole site is six flavours, so the landing shows six. Alternatives rejected: one big hero tub with a menu below (summarises one topic only); a card with a caption (the inherited design). Consequence: the first screen is dense; it needs a visible "open" cue (R1 Krug F2). Fence (the broken rule): a landing should not be a grid of identical cards; kept because identical cards are the six items. Measured: poster bottom 582 of 800 (1280) and 633 of 812 (375), no sideways scroll. Advanced pole: six hues, six silhouettes, one frame. Acceptable pole: tap a labelled tub.

### Move M3: palette from the topic (KEEP-THE-RULE)
Depends on: M1. Anchors: Rule *Gestalt Principles of Perception* (similarity: hue plus shape plus label); Stance *The Art of Looking Sideways*. Intent: replace the generic pale-blue-to-peach gradient with seafood colours on deep water; each flavour gets its own page zone. Alternatives rejected: keep the pastel gradient (R0 Shklovsky F2 "the SaaS template with the product removed"); a neutral zinc palette. Consequence: the dark scheme is the only scheme; tuna and cod needed measured adjustments. Meaning never rests on hue alone: each tile has name, silhouette, numerals.

### Move M4: pages and an honest About (KEEP-THE-RULE)
Depends on: M1, M3. Anchors: Stance *Looking Sideways*; Rule *Elements of Typographic Style* (one measure, one figure form). Intent: six flavour pages (tub, deadpan copy, fish count, score, ingredients, "Contains:", pair link, previous/next), About (what is true, with sources; where the colours come from; how it is built), 404. Facts used and sources (fetched 2026-11-27): sea urchins are echinoderms, not fish; "uni" is sea urchin as food; ikura is salmon roe; nori is seaweed, usually red algae (Pyropia). The word "Japanese" was dropped for "uni" because no fetched text said it. Alternatives rejected: invented "real" trivia (nothing to verify); no facts at all (loses the strongest joke: a sea urchin is not a fish).

### Move M5: Shadw/Vercel, checks and the OG card (KEEP-THE-RULE)
Depends on: M1. Anchors: Counterpoint *Form Follows Function*. Intent: make the guarantee checked, not remembered: build fails on a palette pair under 30, a hue under 3:1, a broken link/anchor, a duplicate id, bad JSON-LD, a relative og:image, a Shadw/Vercel file that disagrees; `check_figures.py` recomputes 51 printed figures from the data and the built HTML; `og_card.py` draws the card from the same tubs. Measured: the build caught the tuna red (2.99:1) and the tool run caught 2.94:1 and a 3.68:1 kicker.

### Move M7: six different vessels (BREAK escalated; owner feedback "a b plus try and refine a better graphical version")
Depends on: M1, M2, M6. Anchors: Breaker *Learning from Las Vegas*; Rule *Gestalt Principles of Perception*; Stance *The Art of Looking Sideways*. Intent: the owner graded the run B+ and asked for a better graphical version; the panel's one open graphic finding (Shklovsky R1 F3, R5 F2) was that only the topper and the colour changed. Each flavour now has its own vessel (tub, waffle cone, bowl, glass jar, maki roll, fish tin), a scalloped scoop with drips and ripples, per-flavour sparkles, tubs that break their tile frame, a wave/scale pattern hero ground and a tilted "Do not eat" stamp. Alternatives rejected: a single hero illustration with the tiles below (summarises less, links separated from the picture); dropping the score bar from the tile (Krug and Holmes asked for the numeral and bar). Consequence: the tile grammar (name, numeral, bar) is unchanged and Shklovsky still calls it habit (R6 F2, optional). Measured: poster bottom 595/800 (1280), 664/812 (375), no sideways scroll, floor 12 of 12, contrast fails 0, figures 51/0.

### Move M6: panel fixes, with a BREAK escalation (KEEP-THE-RULE; Cod Cream is BREAK)
Depends on: M2, M4. Anchors: Rule *Elements of Typographic Style*; Breaker *Learning from Las Vegas*. Intent: answer R1/R2: score numeral and "cursed" on the tile, "Open a tub.", plain "Contains:" line, "We checked" removed, "churned" removed, no claim beyond the source, h1 letter-spacing 0, balanced wraps, one OG margin. Escalation of the existing device (Shklovsky R1 F3/F5): Cod Cream's fish is drawn too large, tilted and half behind the lid, the one tub that is visibly wrong. Alternatives rejected: a second layout for the cod page (a layout that "fails to behave" costs the Mobile Floor), a light scheme.

## 3. Panel Reports

Seats: R5 Johnson, Shklovsky (the art was redrawn at the owner's request); R6 Shklovsky; R0 six seats (Debord, Shklovsky, Holmes, Mace, Cairo, Krug); R1 the same six; R2 Krug, Bringhurst, Johnson (Bringhurst and Johnson are the 7th and 8th seats of the picker's panel, first seated here); R3 Bringhurst, Cairo, Debord; R4 Bringhurst, Debord (confirming the R3 objections only). Every verdict is a file in `panel/R0` to `panel/R3`; none was reconstructed. Findings are in those files; this table lists each seat's verdict and anchor.

| Round | Critic | Anchor used | Verdict |
|---|---|---|---|
| R0 | Debord | The Society of the Spectacle, th. 1 and 4 | OBJECT (F1-F5) |
| R0 | Holmes | Mismatch (Kat Holmes) | OBJECT (F1-F7) |
| R0 | Cairo | How Charts Lie | OBJECT (F1-F8) |
| R0 | Mace | Principles of Universal Design | OBJECT (F1-F7) |
| R0 | Shklovsky | Art as Technique | OBJECT (F1-F5) |
| R0 | Krug | Don't Make Me Think | OBJECT (F1-F5) |
| R1 | Debord | The Society of the Spectacle | PASS (F2-F6 small claim edits) |
| R1 | Cairo | How Charts Lie | PASS |
| R1 | Krug | Don't Make Me Think | OBJECT (F2: nothing shows the tiles are links) |
| R1 | Shklovsky | Art as Technique | PASS, narrowly |
| R1 | Holmes | Mismatch | PASS (conditional) |
| R1 | Mace | Principles of Universal Design | PASS |
| R2 | Krug | Don't Make Me Think | PASS |
| R2 | Johnson | Designing with the Mind in Mind | PASS |
| R2 | Bringhurst | The Elements of Typographic Style | OBJECT (minor, F1-F5) |
| R3 | Bringhurst | The Elements of Typographic Style | OBJECT (narrow: straight apostrophes, figure forms, og label wrap) |
| R3 | Cairo | How Charts Lie | PASS |
| R3 | Debord | The Society of the Spectacle | OBJECT (narrow: "uni", "seaweed", "seafood" not in a quote) |
| R4 | Bringhurst | The Elements of Typographic Style | PASS (F4: "6 fish" in three descriptions) |
| R4 | Debord | The Society of the Spectacle | OBJECT (one sentence: og:image:alt "different seafood", "only seaweed") |
| R5 | Johnson | Designing with the Mind in Mind | PASS (stamp crowds the eyebrow at 375; frame break barely visible; salmon and tuna close) |
| R5 | Shklovsky | Art as Technique | OBJECT (below the lid the six cups are one object; the tile is still a stat tile) |
| R6 | Shklovsky | Art as Technique | PASS (the object is estranged; the frame is still decorated) |

Andon pulled: none. Statements of meaning and artist questions: the seats were briefed from their seat files and returned findings in their own format; this run did not hold a spoken Critical Response Process, and says so.

#### Resolutions, round R0
| Seat: finding | Resolution |
|---|---|
| Debord + Holmes + Cairo + Mace + Shklovsky + Krug: the only picture (`fish-icecream.png`) and favicon are 404 | ADAPT (M1): drawn inline-SVG tubs and an SVG favicon |
| Debord + Cairo + Krug: og:image relative, no og:url/canonical/twitter:card | ADAPT (M5): absolute og:image on the shadw.app address, og:url, canonical, twitter:card, an og.png of 1200 x 630 |
| Holmes + Cairo + Mace + Krug + Shklovsky: footer 2.4:1 | ADAPT (M3): palette rebuilt, every pair measured; the footer is ink on deep |
| Debord + Holmes + Cairo: nothing says it is fiction | ADAPT (M4): kicker, poster note, about page, footer stamp, OG card all say fictional / not for sale |
| Debord + Shklovsky + Krug: one page, no links | ADAPT (M2, M4): six flavour pages, about, 404 |
| Shklovsky: generic pastel card template, copy announces the joke | ADAPT (M3, M4): topic palette, deadpan copy; "worst idea you've ever seen" removed |
| Holmes + Mace + Cairo: hover transition not reduced-motion gated; no focus style; no forced-colors | ADAPT (M6): motion only under `no-preference` and `hover: hover`; 3 px focus outline; forced-colors rules |
| Holmes: emoji lack aria-hidden | ADAPT: no emoji on the new pages |

#### Resolutions, round R1
| Seat: finding | Resolution |
|---|---|
| Krug: nothing shows the tiles are links (F2) | ADAPT (M6): lede ends with an instruction; tile text 14 px |
| Krug: note too long; no score numeral on the tile; "fish in the tub" wraps (F3-F5) | ADAPT (M6): shorter note, "6/10 cursed", label "fish" |
| Holmes: tile figures 13 px, no numeral | ADAPT (M6) |
| Holmes: allergy line circular | ADAPT (M6): a plain "Contains: fish, dairy." line per flavour |
| Holmes: "churned", jargon | ADAPT (M6): "No fish were used in the making of this website"; the phylum is glossed as a group that includes starfish |
| Holmes: no light scheme | DEFERRED: one measured dark scheme; a second palette needs its own measurements; the About page says one dark scheme |
| Holmes: no screen reader / forced colours test | DEFERRED: not available here; stated as not measured |
| Debord: "We checked." claims a check | ADAPT (M6): "See the about page." |
| Debord: nori "dried" is not in the quote | ADAPT (M6): "seaweed, usually from red algae" |
| Debord: red-caviar clause not in evidence | OVERRULE (premise refuted: the fetched Red caviar article says "Red caviar, also known as salmon roe, is a caviar made from the roe of salmonid fishes."; the quote is now in the evidence file) |
| Debord: tuna "raspberry-red ripple" over strawberry ice cream | ADAPT (M6): strawberry-red |
| Debord: byline, licence, GitHub link not in evidence | OVERRULE (premise refuted: LICENSE in the repo is MIT; the repository owner is SolutionsAsService; noted in the R2 evidence) |
| Shklovsky: tiles are a stat-tile frame, tubs share one construction, one template (F2, F3, F5) | ADAPT (M6, BREAK): Cod Cream's fish is oversized, tilted and half behind the lid; the grid break itself DEFERRED (taste) |
| Mace: skip link overlays the logo while focused | DEFERRED (momentary, harmless, logged) |
| Mace: rank links' accessible name unmeasured | ADAPT (M6): aria-label "Cod Cream, 10 out of 10 cursed" |
| Cairo: poster edge not reproduced by the seat (no browser) | DEFERRED: measured by the conductor, which the evidence file says; `measure.py` h1InFold true |

#### Resolutions, round R2
| Seat: finding | Resolution |
|---|---|
| Bringhurst: capitals tracked negative (h1) | ADAPT (M6): letter-spacing 0 |
| Bringhurst: og.png two left margins; labels small | ADAPT (M6): one 64 px margin; 24 px tile labels |
| Bringhurst + Krug + Johnson: orphan "it." / "exist." | ADAPT (M6): "Open a tub.", `text-wrap: balance` on the lede and `pretty` on prose |
| Bringhurst: "Six" vs "6", "6/10" vs "out of 10" | ADAPT (partly): the note counts in words; the tile keeps "6/10 cursed" for width, prose says "out of 10" |
| Bringhurst: tile names float above a gap | ADAPT (M6): the reserved two-line height is removed |
| Bringhurst: system 900 weight varies by device | DEFERRED: accepted; no webfont shipped |
| Bringhurst: the cod screenshot is stale | OVERRULE (premise refuted: the screenshot already shows "It is not a real product."; the evidence file's wording is the same) |
| Krug: "Tap" is wrong on desktop; add a visible cue | ADAPT (M6): "Open a tub."; the visible cue itself DEFERRED (the tile is a bordered link with a hover state) |
| Krug: "6/10" has no label | ADAPT (M6): "6/10 cursed" |
| Johnson: fish count louder than the score | DEFERRED (taste) |

#### Resolutions, round R5
| Seat: finding | Resolution |
|---|---|
| Shklovsky: below the lid all six cups are one object (F2) | ADAPT (M7): six vessels |
| Shklovsky: tail collides with a sparkle; sparkles are a stamp (F4, F5) | ADAPT (M7): per-flavour sparkle positions, the cod has one |
| Shklovsky: the tile frame is a stat tile (F3) | DEFERRED: numerals and bar requested by Krug and Holmes; the tubs now pass the frame (M7) |
| Johnson: stamp competes with the title at 375 (F2) | ADAPT (M7): the stamp sits above the eyebrow on phones |
| Johnson: tub barely breaks the frame (F4) | ADAPT (M7): overshoot -40 px (phone), -64 px (desktop) |
| Johnson: salmon and tuna differ only by hue (F1) | ADAPT (M7): the tuna is in a cone |
| Johnson: fish count competes with the score (F5) | DEFERRED (taste; repeat of R2 F4) |

#### Resolutions, round R6
| Seat: finding | Resolution |
|---|---|
| Shklovsky: tile frame still stands (F2); shared shadow and sparkle (F4) | DEFERRED (optional; one tile breaking its frame, varied shadows) |

## 4. Anchor Ledger

| Anchor | Role | Status | Evidence | Note |
|---|---|---|---|---|
| The Art of Looking Sideways (Alan Fletcher) | Stance | KEEP | deadpan copy and the sea-urchin joke survived R1 Shklovsky F4 "the strongest device" | |
| Gestalt Principles of Perception | Rule | KEEP | R2 Johnson F2/F3: six tubs grouped, separated by hue and silhouette | survived: Johnson F4 (loud fish count), deferred |
| The Elements of Typographic Style (Robert Bringhurst) | Rule | ADAPT | R2 Bringhurst F1-F5 adapted (tracking, margins, rag) | |
| Learning from Las Vegas | Breaker | KEEP | the poster as signboard; R1 Shklovsky "narrowly PASS" | survived: Shklovsky F2 (stat-tile frame) |
| Form Follows Function (Louis Sullivan) | Counterpoint (dotted) | KEEP | the build refuses a wrong figure, contrast or link | |
| The Society of the Spectacle (Guy Debord) | Panel seat | KEEP | R1 PASS | |
| Art as Technique (Viktor Shklovsky) | Panel seat | KEEP | R1 PASS narrowly | |
| Don't Make Me Think (Steve Krug) | Panel seat | KEEP | R2 PASS | |
| Mismatch (Kat Holmes) | Panel seat | KEEP | R1 PASS conditional | light scheme deferred |
| The Principles of Universal Design (Mace) | Panel seat | KEEP | R1 PASS | |
| How Charts Lie (Alberto Cairo) | Panel seat | KEEP | R1 PASS | |
| Designing with the Mind in Mind (Johnson) | Panel seat | KEEP | R2 PASS | |

## 5. Frontier and carry-forward

Live Frontier: the table in section 1, updated: nothing OPEN after M6; four DEFERRED with reasons. Carry-forward facts are in `CARRY-FORWARD.md`.

#### Resolutions, round R3
| Seat: finding | Resolution |
|---|---|
| Debord: "Uni is sea urchin as food" is not in the quote; site contradicts itself ("roe (uni)") | ADAPT (M6): the fetched line "In Japan, sea urchin is known as uni" is now the source; "uni" is "the Japanese name for sea urchin"; palette text says "sea urchin (uni)" |
| Debord: "Nori is seaweed" / "dried" not in the quote | ADAPT (M6): "Nori is usually made from red algae", with the Pyropia quote |
| Debord: "each with a different seafood" has no source | ADAPT (M6): "something from the sea" |
| Debord: "No fish were used in the making of this website" unbacked | OVERRULE (premise refuted: the site is code and drawings, there are no images of fish or photographs, and it is labelled a joke; the sentence is the footer's deadpan) |
| Bringhurst: straight apostrophes | ADAPT (M6): the build converts them to ’ on every page |
| Bringhurst: figure forms mixed | ADAPT (M6): the convention is stated once on About; the descriptions were fixed after R4 |
| Bringhurst: og.png "Salmon Swirl" wraps | ADAPT (M6): 21 px labels |
| Cairo: Ikura Pop shows 0 fish but "fish roe" in Contains | OVERRULE (premise refuted: roe are fish eggs, not whole fish; the tile says "0 fish", the page says "none whole") |

#### Resolutions, round R4 (applied after the last round: measured, not re-judged)
| Seat: finding | Resolution |
|---|---|
| Bringhurst: "6 fish" digit in three description strings | ADAPT (M6): "six fish"; build and figure check re-run |
| Debord: og:image:alt "a different seafood", salmon and salmon roe are one animal | ADAPT (M6): "something from the sea stuck in the scoop: salmon, tuna, sea urchin, salmon roe, nori and cod" |
| Debord: "It is only seaweed", "nori seaweed" | ADAPT (M6): "It is only nori", palette text "nori", Contains "nori (red algae), dairy"; no page now says "seaweed" (grep: 0) |

## 6. Stop test, final-state figures and compliance

**Stop test.**
- S1 Frontier: no OPEN items; four DEFERRED with reasons (section 1). Met.
- S2 A WHOLE round with PASS from every required critic and no Andon: **not met.** The last judged state (R5/R6) has PASS from Johnson and Shklovsky; the other required seats last sat on the earlier art (R3/R4), and Debord's last two sentences were never re-judged. R3 returned OBJECT from Bringhurst and Debord (narrow); R4 (a confirming round of two seats, not WHOLE) returned PASS from Bringhurst and OBJECT from Debord, whose last two sentences were fixed after the round and not re-judged.
- S3 Saturation (two consecutive quiet WHOLE rounds): **not met.** Every round from R0 to R3 produced ADAPTs.
- S4 Ambition push: Cod Cream's tub (oversized, tilted, half behind the lid) is the push of the Breaker (the sign as the building). Measured delta: the cod's drawn width went from the same silhouette as the others to a fish ~1.3 times the scoop, 14 degrees off level (visible in panel/R1/cod-cream-1280.png before and after); R2 Johnson F5 judged it "a genuine pop-out". Whether the other five stay too tame (Shklovsky R1 F2/F3) is DEFERRED. Met as a push; not re-run through S2/S3.
- S5 Dotted edges: `venturi2 -.-> sullivan` applied (the build refuses a wrong figure); the others declined with reasons (section 1). Met.

The run is **incomplete** under the stop conditions: S2 and S3 are not met. Resume point: one WHOLE round (Debord, Bringhurst, Holmes, Krug, Mace, Cairo, Shklovsky, Johnson) on the current `site/`, then a second quiet round.

**Step 2g: every figure the site prints, re-measured at the final state** (after the last edit; `python3 _src/build.py` and `_src/check_figures.py` re-run).
| Printed figure | Procedure | Final value | Result |
|---|---|---|---|
| "Six flavours, six fish between them, three flavours with none" (home note, meta descriptions) | count and sum from `flavours.json`; `check_figures.py` reads the built HTML | 6 flavours; 3+1+0+0+0+2 = 6 fish; 3 flavours with 0 | reproduced (check 51 of 51) |
| Each tile's fish count and score (3/6, 1/9, 0/7, 0/8, 0/3, 2/10) and each flavour page's | `check_figures.py` compares tile, page and meter cells with the data | all equal | reproduced |
| Ranking order Cod 10, Tuna 9, Ikura 8, Uni 7, Salmon 6, Nori 3 | sorted from the data | same order | reproduced |
| "The closest pair of hues is 34 apart (CIE76)" (About) | `build.py` computes CIE76 over every pair | 34.3 | reproduced |
| og.png is 1200 x 630 | PNG header read by `check_figures.py` | (1200, 630) | reproduced |
| Sitemap lists 8 pages | counted by `check_figures.py` | 8 | reproduced |
| Four sourced facts | quotes in `panel/R4/evidence.md` from the fetched Wikipedia text | each fact is a quoted line | reproduced on 2026-11-27 |
Other measured values (not printed on the site): poster bottom 582 of 800 at 1280 and 633 of 812 at 375; no sideways scroll on 9 pages at 1280, 390, 375; floor 12 of 12 at 360/390/430; contrast fails 0 on 9 pages at 390 and 1280.

**Double loop.** The criterion (MAYA, claims you can back) held; the panel did the most work where it disagreed with the conductor's own evidence file: Debord found three claims the quote under them did not hold, and the first "fact" I wrote ("uni is the Japanese word") was one of them. The graph's failure: nothing in the Adaptive criterion tells a run for a joke site how much strangeness to keep; the polish passes (R2, R3) moved the site toward a tidy product page while Shklovsky asked for it to misbehave. Graph amendment: add a Rules/Breaker node for deadpan or anti-design in service of a joke (for example *Learning from Las Vegas* already, plus a comedy-craft anchor) and seat Critic: Wit (Fletcher) (`crit_wit_fletcher`, never seated here) on joke sites. Process amendment: verify each fact against a sentence that says it before writing it, not after a seat objects.

**Compliance Check**
- [x] Tooling inventory done; tool used for each job (section 1)
- [x] Mode stated with the reason (Adaptive; Full)
- [x] Panel seated from `pick_panel.py`, every seat briefed from its `seats/` file; no bound was set by the person. `crit_wit_fletcher` and `crit_prov_shklovsky`'s rival pairing were not all seated: Fletcher was never seated (see double loop)
- [x] Seed with exact labels, one dotted-edge counterpoint, a living Frontier (section 1)
- [x] Run type stated (Full); no freeze applies
- [x] Mobile Floor measured at R0 (11 of 12 rows) and at the final state (12 of 12 at 360/390/430); a real phone was not available and is needed for touch and rendering checks
- [x] Shadw- and Vercel-configured and checked by the build (root and inner `vercel.json`, `fluid.json`, root redirect, root-anchored `.vercelignore`, absolute `og:image` on `https://fish-site.shadw.app/`). Not deployed from here
- [x] Palette from the topic, source named, one hue per category, min pairwise ΔE 34.3 (rule 30), contrast measured; one dark scheme only, so light is not measured
- [x] Landing leads with one poster graphic that summarises all six flavours, bottom edge above the fold at 1280 x 800 and 375 x 812. It does not link About; About is in the header
- [x] At least one BREAK move taken (M2, and the Cod Cream push); no quota used
- [x] A Decision Record before each move with dependencies (section 2)
- [x] A Panel Report per round (section 3); each critic cites something observable (the files in `panel/`)
- [x] Every OBJECT resolved ADAPT, OVERRULE or DEFERRED, dependents noted (section 3)
- [ ] WHOLE rounds run; S1 to S5 each shown as met: **S2 and S3 not met** (see Stop test)
- [x] Every figure re-measured at the final state, with the procedure
- [x] Anchor Ledger complete (section 4); no live graph tooling, so no rendered graph
- [x] Double-loop paragraph written
- [ ] Run recorded in the ledger (`import_log.py`, `rate_seats.py`): **not yet**; the DADA repositories are at hand and this is the next step
- [x] Final reply states the mode, the tools, the stop conditions and everything skipped
