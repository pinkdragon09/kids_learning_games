# Geometry problem sets, step by step (unlisted): plan

Landscape 1920×1080, about 2:20 to 3:10, Helen's narration, folders `gps-NN-<slug>`. Scene structure as in
the amc8-tutorial skill: the challenge, strategy, worked solution, check another way, common mistake,
your turn (original problem), recap. Posted as unlisted videos (the user uploads; the coordinating
session sets them to unlisted).

**Sources.** Only publicly posted past AMC contest problems that the AoPS Wiki indexes, credited exactly
as in the amc series ("AMC problems are copyright the Mathematical Association of America (MAA). This
channel is not affiliated with or endorsed by the MAA."). No problems, solutions or diagrams from AoPS
books, courses, Alcumus or paid problem sets. Solutions, diagrams and narration are our own (the wiki's
solution text is never copied), and the Your Turn problem is always original. Nothing uses AoPS in titles
or branding.

AMC 10 and AMC 12 pages could not be read: the AoPS wiki answers curl with HTTP 403 (and WebFetch too), so
this first set uses AMC 8 only, from the local copies of the public wiki pages in `math/amc8/past-tests/`.
Answers were checked against the official answer keys there and worked by hand. No problem repeats
amc-01 to 51 or geo-09 to 16.

## Problems (easier to harder)

| # | Folder (suggested) | Problem | Big idea | Concept video | Answer | Source |
|---|---|---|---|---|---|---|
| 01 | gps-01-rectangle-and-triangle-trapezoid | 2014 AMC 8 #14 | Equal areas give the missing leg, then a 5-12-13 triple | geo-05 area tricks, geo-03 Pythagorean theorem | B (13) | 2014 AMC 8 Problem 14 (MAA), local copy |
| 02 | gps-02-triangle-on-a-grid | 2015 AMC 8 #19 | Box the slanted triangle and subtract the corner triangles | geo-07 coordinates, geo-05 area tricks | A (1/6) | 2015 AMC 8 Problem 19 (MAA), local copy |
| 03 | gps-03-rectangle-from-its-midpoints | 2022 AMC 8 #18 | The midpoint shape has exactly half the rectangle's area | geo-07 coordinates, geo-05 area tricks | C (40) | 2022 AMC 8 Problem 18 (MAA), local copy |
| 04 | gps-04-two-isosceles-triangles | 2011 AMC 8 #16 | Draw the height: each splits into right triangles from triples | geo-03 Pythagorean theorem, geo-08 helpful line | C (A = B) | 2011 AMC 8 Problem 16 (MAA), local copy |
| 05 | gps-05-circles-inside-a-circle | 2018 AMC 8 #15 | Double the radius, four times the area | geo-04 similar figures (area scales by the square) | D (1) | 2018 AMC 8 Problem 15 (MAA), local copy |
| 06 | gps-06-triangle-versus-hexagon | 2012 AMC 8 #23 | Cut both into the same small equilateral triangles | geo-05 area tricks | C (6) | 2012 AMC 8 Problem 23 (MAA), local copy |
| 07 | gps-07-circles-through-each-others-centers | 2016 AMC 8 #23 | Radii make an equilateral triangle; then chase angles | geo-06 circles, geo-02 triangle angle sum | C (120) | 2016 AMC 8 Problem 23 (MAA), local copy |
| 08 | gps-08-semicircles-on-a-right-triangle | 2013 AMC 8 #23 | Turn the area and arc length into diameters, then a triple | geo-03 Pythagorean theorem | B (7.5) | 2013 AMC 8 Problem 23 (MAA), local copy |
| 09 | gps-09-cut-the-octagon-in-half | 2010 AMC 8 #17 | Half the area is 5: the triangle must hold 4 | geo-05 area tricks | D (2/3) | 2010 AMC 8 Problem 17 (MAA), local copy |
| 10 | gps-10-triangle-inside-a-triangle | 2023 AMC 8 #19 | Side ratio 2 : 3 means area ratio 4 : 9 | geo-04 similar triangles | C (5 : 12) | 2023 AMC 8 Problem 19 (MAA), local copy |

## Status

- Plan written 2026-12-13. Made after geometry batch 1 (geo-01 to 05), in batches of 5.
- No commit, push or upload. Unlisted when uploaded (the user decides).
- Status 2026-12-13 (session paused):
  - gps-01 to 05 are generated (`python3 tools/make_geo.py gps-01 ... gps-05` from videos/), pass lint, and the layout stills are checked. gps-04's cover frame and its Your Turn "?" were fixed.
  - gps-01 TTS is done. It needs two re-takes before rendering:
    - s3: Whisper heard "C E" as "CES"; reword if a re-take fails.
    - recap: the "Let's recap" opening was dropped.
  - gps-02 TTS was stopped partway, so redo all of gps-02, then gps-03 to 05. Run TTS one video at a time, never in parallel.
- To resume, run these from the repo root with `PY=../_voice_clone/.venv/bin/python`:
  1. TTS: `$PY videos/tools/tts.py <dir> ../_voice_clone/ref/helen_ref.wav`, then `$PY videos/tools/asr_diff.py <dir>`.
  2. Re-takes: add `--only id1,id2 --seed 23`.
  3. Render: `$PY videos/tools/timeline.py <dir>`, then `$PY videos/tools/render.py <dir>`, then delete `out/video_only.mp4`.
  4. Finish with `make_srt.py`, then `.claude/skills/amc8-tutorial/scripts/chapters.py` and `qa.sh` (−17 to −13.5 LUFS, peak ≤ −1, 2:20 to 3:10).
- After gps-01 to 05: gps-06 to 10. Re-read the full 2010 #17 text before writing gps-09.
