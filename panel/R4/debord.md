# Critic: Provocateur (Debord), R4

- Anchor used: The Society of the Spectacle, thesis 1 and the image that stands in for the thing: a caption may not promise more than the quote under it holds.
- Observed: about.html "What is true" list, index.html line 81, nori-mint.html, uni-gold.html, og:image:alt on all six flavour pages plus index and about (grep of every .html and llms.txt).
- R3 objections:
  - "Uni is sea urchin as food": CLOSED. about.html now says "Uni is the Japanese name for sea urchin", with the fetched quote "In Japan, sea urchin is known as uni." The food claim is gone.
  - "Nori is seaweed": CLOSED on the fact line ("usually made from red algae", quoted). Residue in F2.
  - "each with a different seafood": NOT closed. It survives in every page's og:image:alt. The lede was fixed ("something from the sea").
- Findings:
  - F1 [claim] og:image:alt, all 8 pages: "each topped with a different seafood: salmon, tuna, sea urchin, salmon roe, seaweed and cod". No quote calls seaweed seafood. Salmon and salmon roe are one animal, so "different" is false by the site's own ikura fact.
  - F2 [claim] nori-mint.html tag and meta description, llms.txt, og:alt, about.html palette: "It is only seaweed" and "nori seaweed". The quote says red algae, not seaweed. This is a lighter oversell, but it is the same thing I flagged before.
  - F3 [premise] about.html palette: "bluefin tuna" and "natural colours of the seafood on a sushi counter" carry no quote. They sit under "hex chosen by eye", so they read as authorial, not as fact. No change needed.
- Verdict: OBJECT (one sentence, repeated; the fix is small)
- Requested change: F1: change the alt to "each topped with a different sea ingredient" or "salmon, tuna, sea urchin, salmon roe, nori and cod", and drop "different". F2: write "It is only nori" in place of "only seaweed", or add a quoted line that nori is a seaweed.
