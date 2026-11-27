# Critic: Craft (Bringhurst), R2 (whole round)

- Anchor used: The Elements of Typographic Style: capitals want added space, never less; one measure and one set of figure conventions throughout; the rag is the designer's to shape.
- Observed: site/css/site.css; panel/R1 landing-1280, landing-375, cod-cream-1280; site/og.png. Note: the cod-cream-1280 screenshot still shows the old stamp ("It is not a real product."), not the evidence's new wording; I judged the CSS and the screenshot's layout only.

Findings:
F1 [defect] h1 is uppercase 900 with letter-spacing -.02em (CSS line 18-19). Capitals set negatively tracked read clotted ("FISH ICE CREAM", landing-1280); the kicker, stamp and facts caps correctly carry +.06 to +.14em. Mixed-case h2 may keep -.02em; the caps h1 should not.
F2 [defect] og.png: headline left edge ~65px, tile row left edge ~40px; two margins on one card. Tile labels (~20px on 1200) fall to ~10px in a 600px preview, so the names are unreadable at the size the card is mostly seen.
F3 [defect] Rag: at 375 the lede ends with "it." alone; at 1280 "exist." is orphaned from its sentence. No text-wrap: balance/pretty is set.
F4 [defect] Figures are inconsistent: the lede says "Six flavours", the note beneath it "6 flavours"; tiles print "6/10", the ranking and flavour pages "out of 10". Choose one; "6 of 10" is the plainer form.
F5 [defect] Tile rhythm: .t-name reserves min-height 2.3em, so one-line names (Salmon Swirl at 1280) float above a hole before the numeral. Align names to the bottom of their box or equalise.
F6 [claim] Scale is sound: 17px/1.55 body; measures 48, 58, 62 and 72ch; display 86px against h2 35px against body is a clear ratio; tile text of 14px (14.4 above 400px) suits a phone held at arm's length.
F7 [premise] "900 weight" is requested of a system-ui stack. Many system faces have no 900 and synthesise or drop to 700, so the display voice varies by device. Not measured on any other platform.

Verdict: OBJECT (minor; none of F1-F5 blocks reading)

Requested change:
F1 letter-spacing .01em on caps h1 and .brand-sized caps. F2 one left margin on og.png; raise tile labels to ~28px. F3 text-wrap: balance on .lede, pretty on prose. F4 unify numerals and "of". F5 bottom-align the name or drop the reserve. F6 none. F7 name a webfont or accept the variance in about.
