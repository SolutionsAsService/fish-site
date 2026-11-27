# Critic: Provocateur (Debord), R0 premortem

- Anchor used: The Society of the Spectacle (Debord), thesis 1 ("all that once was directly lived has become mere representation") and thesis 4 (the spectacle is a social relation mediated by images). Here the image is the product and the product is an image.

- Observed: index.html line 27-30 and the screenshots (1280 and 390): the only picture, fish-icecream.png, is a 404. The alt text asserts "A tub of ice cream with real fish on top"; the card shows that sentence in a 24 px strip. The caption says "SEAFOOD FLAVOR - the worst idea you've ever seen", and the og:description repeats it. The meta description says "Absolutely cursed". No link, no second page, nothing sourced (evidence file).

Findings:
- F1 [claim] The alt text promises a tub with "real fish"; the thing behind the promise does not exist on the page. An image of a claim, not a claim. Once a picture is added, "real" must be true of it or removed.
- F2 [claim] "SEAFOOD FLAVOR" and "worst idea you've ever seen" announce a product and a superlative. Nothing says the product is fiction, a mock-up or a drawing. "For jokes only" is the only disclaimer, in 2.4:1 grey at footer size.
- F3 [defect] og:image is relative and 404s, so every shared card shows a promise with no picture. Same for favicon.
- F4 [premise] A one-screen joke with zero links is pure display: nothing to do, read or verify. More pages must hold something checkable (how the picture was made, what is real, what is invented), not more decoration.
- F5 [claim] Any new page that cites a real seafood ice cream (e.g. a regional flavour) must name a fetched source, or call it invented.

Verdict: OBJECT

Requested change:
- F1: add a real picture; make the alt text describe it exactly; state in the caption how it was made (photo, render, drawing).
- F2: say plainly, at readable contrast, that the flavour is fictional and not for sale.
- F3: absolute og:image URL, existing file, plus favicon.
- F4: an About page that separates fact from invention.
- F5: cite or label as invented.
