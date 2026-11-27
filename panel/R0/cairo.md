# Critic: Evidence (Cairo), R0

- Anchor used: Cairo, How Charts Lie: a claim is only as good as what a reader can check. Applied to a page: every printed claim and every promised asset must be reproducible.
- Observed: I ran the server (http://127.0.0.1:4400/). index.html and styles.css return 200. fish-icecream.png and favicon.png return 404 (index.html:10, :16, :28). The alt text at index.html:29 describes a picture the reader cannot see. At 1280 and 390 px, the screenshots show a broken-image alt line where the picture should be. I recomputed contrast: footer #9ca3af is 2.37 to 2.40:1 on the gradient (styles.css:109), against the 4.5:1 needed. Subtitle #6b7280 is 4.52 to 4.57:1, which passes, but only just. Pages: 1. Links: 0.

Findings
F1 [defect] The only picture is missing (404), so the page's central "worst idea you've ever seen" claim has no evidence on screen.
F2 [defect] The og:image path is relative and 404s (index.html:16), so a shared card shows no image. No og:url, canonical or twitter:card.
F3 [defect] favicon.png 404s (index.html:10).
F4 [defect] Footer contrast is 2.4:1 (styles.css:109); the sentence "Do not eat." is a safety line and must be readable.
F5 [claim] "real fish on top" (alt, index.html:29) is stated as fact. If the image is generated or staged, the page must say so. Nothing is sourced.
F6 [claim] "Absolutely cursed" (index.html:8) and "worst idea" are opinion, which is fine as jokes. But nothing states the product is fiction, so a reader could take it for a real product.
F7 [premise] The brief asks for "verified claims" and "several pages", yet the inherited page has no checkable claim and no second page. The claims audit has nothing to audit until copy is added; any new fact (a recipe, a nutrition or safety figure, a history) needs a named source.
F8 [defect] The card hover transition is not gated by prefers-reduced-motion (styles.css:65).

Verdict: OBJECT

Requested change
F1/F3: ship real image and favicon files, and re-check that they return 200.
F2: use an absolute og:image URL, plus og:url, canonical and twitter:card.
F4: use at least #6b7280 for the footer.
F5/F6: state "fiction / not a real product" and where the picture comes from.
F7: every new factual sentence must carry a source and be checked against it.
F8: gate the transition with prefers-reduced-motion.
