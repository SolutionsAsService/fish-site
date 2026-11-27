# R0 evidence: fish-site as inherited (commit f3fbff1), measured 2026-11-27

Artifact: /home/user/fish-site/index.html (31 lines) + styles.css (2.2 KB). Screenshots: panel/R0/inherited-1280.png, inherited-390.png (opened by the conductor; both show a 24 px-high broken-image alt text where the picture should be).

- Brief (owner): "a dada run on this joke site, make it our quality standards now". Owner's own words on the site: "joke". Site copy: title "Fish Ice Cream", "For jokes only", "SEAFOOD FLAVOR — the worst idea you've ever seen.", "Made for laughs. Do not eat."
- Pages: 1 (index.html). Links on the page: 0. No nav, no other page. Landmarks: main, header, footer.
- Assets referenced but absent: `fish-icecream.png` (the page's only picture and og:image: HTTP 404), `favicon.png` (404). The picture is 24 px high at both widths (alt text only); the first screen at 1280 x 800 and 390 x 844 holds a heading, one line and alt text. bodyH = viewport height (nothing below).
- og:image is relative (`fish-icecream.png`), so a social card would not resolve; no og:url, no twitter:card, no canonical, no JSON-LD.
- No `vercel.json`, `fluid.json`, root redirect or `.vercelignore` (the DADA Shadw/Vercel rule for websites).
- Colour: footer text #9ca3af on the gradient background (#eef9ff to #fff7f2) = 2.4:1 (needs 4.5:1 for 12.8 px text); subtitle #6b7280 = 4.57:1 (passes). Background is a generic pale-blue to peach radial gradient; card is white; no palette derived from the subject.
- Floor (`check_floor.py --web .`, 360/390/430 px): 11 of 12 rows hold; the failing row is M10 (n failing rows = 1 at each width).
- Horizontal scroll: none (0 px). Hover is gated by `@media (hover: hover)`. Reduced-motion: the card hover transition is not gated by prefers-reduced-motion (the hover is already hover-gated).
- Claims on the page: none checkable. "the worst idea you've ever seen" is the owner's joke. Nothing says it is fiction, nothing is sourced.
- Everything else (CONTRIBUTING.md, LICENSE MIT) is in place; git history has two commits by "Noah B" (via GitHub) and one by SolutionsAsService.
