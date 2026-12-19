# Handoff: chapter depth task (Dec 6, 2026)

Goal: every chapter in site/ matches Dan Hollick's real chapter depth (figures per
section, worked mechanisms, diagrams). Judge depth, not word count.

## State
Done and pushed (21 chapters + home label/byline fix c928079). See git log.
Remaining chapters, in priority order (base ::fig count vs Dan's real count):
1. (DONE) how-to-make-a-font 59 figs vs 74
1. (DONE) scalable-vector-graphics 44 figs vs 61
2. drawing-curves (chunk 6922; chapters.json had SVG and curves chunks swapped, now fixed) (dump incomplete: interactive components broke the page dump; inspect
   the live chapter chunk first before writing figures)

## Workflow per chapter
1. Read base/<slug>.md (the dump of the current chapter markdown). Its ::fig lines are
   Dan's real captured art served via site/_data/media_map.json - keep them, count them.
2. Write diagrams/<slug>.py with a figs() returning {name: D(...)} using dg.py (D, text,
   box, arrow, table, bars, axes, plot, rect, _flow, colors). Compute real data where
   possible (hashes, blend math, curves).
3. Write patch/<slug>.md: lines '@@ <anchor>' then '::dg name | Caption |'. Anchors are
   CASE-SENSITIVE substrings of a base block. END/START are special anchors.
4. Build: cd tools && pkill -f chrome; timeout 110 python3 gen.py build <slug>
   (RESUME=1 to continue a timed-out render; ONLY=a,b to re-render specific figs).
   Output line shows total figs and words; renders land in site/media/dg-<slug>-*.png.
5. Contact sheet: python3 /tmp/mksheet.py <slug> 4 -> /downloads/<first4><n>.png, then
   view each. Common flaws: caption overlapping axis labels, bottom caption clipped by
   canvas height, text overflowing boxes. Fix, rebuild with ONLY=..., re-check.
6. Commit: git add -A site tools && git -c user.name=Jeff9James -c user.email=x@x commit
   -qm "<slug>: add N figures". Push via vault PAT (never store the PAT in the repo).
7. Verify live after Cloudflare deploys: https://makingsoftware-replica.pages.dev/chapters/<slug>

## Rules
- Keep the ::banner unofficial-completion notice and Dan's original intro text.
- Do not edit Dan's original chapters beyond inserting ::fig lines.
- Figures are original code-drawn diagrams in Dan's visual style (some computed from real
  data), NOT his artwork and NOT interactives.
- Dan's figure counts come from routes.json words_claimed and the 7213-*.js metadata chunk.

## After all chapters
1. Repo README authorship note.
2. Obsidian: read ~/obs/AGENTS.md and ~/obs/_Meta/Vault Rules.md, write note in
   ~/obs/Benhur/Notes/ (properties tags/persona/date/status), append line to
   ~/obs/Daily/<date>.md, commit "Benhur: ...", git pull --rebase, push, delete PAT file.
3. Fresh live-browser render check: home + a fresh chapter at 1200px and 390px, count
   <img in rendered DOM.
4. Delete PAT file. Report to Main with per-chapter before/after figure counts, commit
   hashes, live URL, render check, and what was NOT done.

## Linter traps (learned the hard way)

- **A chapter with only level-three headings scores zero sentences.** `lint_voice.credited_opening()` treats everything before the first `## ` heading as the credited opening of a Dan chapter, so if a chapter has no level-two heading at all, every paragraph is exempt and the lint reports `0 sentences, mean 0.0`. Promote four section headings to `## ` and it scores normally.
- **`poly()` in `dg.py` closes the path by default.** A curve drawn with `d.poly(pts, sw=5)` comes out as a closed polygon with a chord across it. Pass `close=False` for curves, or use a wrapper that defaults it.
- **Check the rendered PNG, not the code.** Two figure bugs shipped past a careful read of the generator: the closed-polygon chord above, and a fill-rule figure drawn as a star, which does not demonstrate a fill rule at all. Open the image.
