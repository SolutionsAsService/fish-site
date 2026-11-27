Seat: Critic: Evidence (Cairo), R1 whole round

- Anchor used: Cairo, How Charts Lie. A number must be reproducible by the reader, and a scale or omission must not mislead.
- Observed: ran `measure.py --web site --page index.html --preset all --widths 1280,375`. Overflow 0 and contrast fails 0 at both widths. Touch targets under 44: 0. Tiny text: 0. h1InFold true. Re-read flavours.json against index.html. Checked every href/src in all 9 pages. Read the Shadw files and og.png (1200x630, present).
- Findings:
F1 [claim] True. Printed figures all match flavours.json: fish 3+1+0+0+0+2 = 6 ("6 fish between them"), "3 flavours with none", "6 flavours", ranking 10/9/8/7/6/3 in order, Cod Cream 10 and Nori Mint 3 as stated.
F2 [claim] True. Links: 0 broken internal links. Sitemap lists 8 clean URLs and all resolve to files. External links are Wikipedia x3 and GitHub, which I did not fetch.
F3 [claim] True. og:image is absolute (https://fish-site.shadw.app/og.png), width/height 1200x630 match the file. Shadw files agree: both vercel.json (outputDirectory "site" and "."), fluid.json (project fish-site, static_dir site, route "/"), root redirect, root-anchored .vercelignore.
F4 [premise] I could not reproduce the poster bottom edge (287/584 at 1280, 226/652 at 375). The Playwright browser is not installed and the MCP navigate returned 405. Only measure.py's h1InFold:true and 0 px overflow are my own result. The bottom edge rests on the evidence file.
F5 [claim] The scale is honest. The "cursed" scores are labelled the author's opinion, "not a survey", and the invented numbers are labelled invented. Nothing is a chart with a truncated axis. The only omitted cases are the two "0 fish" tiles, and the page says so.
F6 [premise] Not independently checked: the "uni is sea urchin as food" and "ikura is salmon roe" sources (about.html cites Wikipedia; I did not fetch). The evidence file itself says "uni" as a Japanese word is unverified, and the site no longer claims it, which is correct.
F7 [defect] Minor: measure.py "state" and "cross" probes error (no [data-copy] buttons, getAnimations null). These are tool or page-shape mismatches, not site faults, but they leave reduced-motion unverified by this tool.
- Verdict: PASS
- Requested change: none required. Optional: log F4 and F7 as unmeasured in the next evidence file.
