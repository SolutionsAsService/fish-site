# Critic: Inclusion (Mace), R0

- Anchor used: The Principles of Universal Design (Mace et al.): Perceptible Information, Tolerance for Error.
- Observed: evidence.md, both screenshots. `.footer small` #9ca3af, 2.4:1 at 12.8 px. `fish-icecream.png` is a 404, so the card shows 24 px of alt text. styles.css has no `:focus-visible`, `forced-colors` or `prefers-reduced-motion` rule. index.html has 0 links, buttons or inputs.
- Findings:
F1 [defect] `.footer small` fails 4.5:1 and carries "Do not eat."
F2 [defect] `.card img` 404: the caption captions nothing; alt text describes an absent picture.
F3 [premise] Focus visibility: a real Tab press has nowhere to land. This is vacuous, not a pass; no focus style exists, so the first control added gets the unchecked browser default over the gradient.
F4 [defect] `.card` transition and `translateY(-4px)` ignore `prefers-reduced-motion`.
F5 [premise] Forced colours: `.card` is separated only by `box-shadow`, which forced-colors strips. Untested.
F6 [claim] WCAG 2.5.8 spacing: not applicable, 0 targets; re-run when navigation arrives.
F7 [defect] The 🐟🍨 in `.header p` lacks `aria-hidden`.
- Verdict: OBJECT
- Requested change:
F1: footer text at least 4.5:1, at least 14 px.
F2: ship the image, or an inline SVG carrying the joke.
F3: add `:focus-visible` outline, 2 px, 3:1; Tab-test once a control exists.
F4: gate the transition in `prefers-reduced-motion: no-preference`.
F5: `@media (forced-colors: active)` with `.card { border: 1px solid CanvasText }`.
F6: re-run later.
F7: `<span aria-hidden="true">`.
