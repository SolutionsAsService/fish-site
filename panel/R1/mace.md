Anchor used: The Principles of Universal Design (Mace et al.): Perceptible Information, Equitable and Flexible Use, Low Physical Effort, Size and Space for Approach.

Observed (Playwright Tab, index at 1280 and 375, salmon-swirl at 1280; focus never lost, wraps to body after the last link):
- Every stop gets `:focus-visible { outline: 3px solid #C8E83A; outline-offset: 3px }` (site.css:14). Outline against surface: header/footer 12.98:1, tile 9.86, rank row 11.47, flavour wash 10.71.
- Skip link first on every page, shows at top 8px, 190x50, signal fill; target `main#main`. Its outline sits on the page ground (offset 3px), so the fill-on-fill 1.00 is not a defect.
- Tab order follows DOM and reads in sequence: header, six tiles, ranking, about link, footer. Targets 44px high, except "The about page" (20px, inline in a sentence, so exempt under 2.5.8).
- Tiles carry name plus "N fish in the tub"; the ranking carries the number; meters have role=img with aria-label "Cursedness 6 out of 10". Colour is never the only channel.
- Forced-colors emulation: outline stays solid 3px. CSS gives tiles, bars and meter cells CanvasText borders and fills (site.css:119). Reduced motion: the lift and the bob sit inside `no-preference` and hover (site.css:113).

Findings:
F1 [claim] Focus visibility, skip link and tab order hold; no defect found.
F2 [defect] Skip link overlays the home link (x16-206 over x66) while focused; harmless but hides the logo's own focus ring for one stop.
F3 [premise] Rank link names: spans abut ("Cod Cream10" in textContent); the accessible name was not measured, so a missing separator is unproven.
F4 [claim] Forced-colors and screen reader behaviour: rules read, not seen; outline colour there is system-chosen (reported rgba(5,0,73,.8)), unconfirmed visible.
F5 [premise] Tile text 13px on phones passes the 12px floor but is small; cursed-score tiles rely on the number, not hue.

Verdict: PASS

Requested change: F2 move skip link to top 8px below the logo row or accept. F3 add a visible separator or aria-label "Cod Cream, 10 of 10". F4 view in a real forced-colors browser. F1 and F5 none.
