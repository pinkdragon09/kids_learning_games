# Geometry tutorials: plan

Landscape 1920×1080, about 2:20 to 3:10, Helen's narration, folders `geo-NN-<slug>`. Generator:
`videos/tools/make_geo.py` (same pipeline as the AMC series: `.claude/skills/amc8-tutorial/SKILL.md`).

**Sourcing.** The public AoPS Wiki topic pages (and similar free pages) were used only to choose which
concepts, theorems and strategies to teach. Every explanation, diagram, example and practice problem is
written in our own words. No text, figures or problems are copied from AoPS books, courses or wiki prose,
and nothing in a title or description uses "Art of Problem Solving" or AoPS or implies an affiliation.
Contest problems are publicly posted past AMC 8 problems (local copies of the public wiki pages are in
`math/amc8/past-tests/`), each credited to the MAA as in the amc series, and none repeats amc-01 to 51.
Answers were checked against the official answer keys and worked by hand.

Note: the AoPS wiki refuses automated fetches (HTTP 403), so the topic pages in the sources column are
listed by page name and were not re-fetched for this plan.

## Part 1: concepts and strategies

Scenes (7 chapters): The idea, Why it works (a short visual proof), Example 1, Example 2, Common mistake,
Your turn (pause 5 s), Recap and CTA.

| # | Folder | Concept | Picture / visual proof | Your turn (original) | Sources (topic choice only) |
|---|---|---|---|---|---|
| 01 | geo-01-angle-chasing | Angle chasing: straight lines make 180°, vertical angles match, parallel lines copy angles | Two lines cross, the angle pairs light up; a transversal slides along parallel lines carrying its angle | Find a missing angle using a parallel line and a straight line | AoPS Wiki: Angle, Parallel; Wikipedia: Transversal (geometry) |
| 02 | geo-02-triangle-angle-sum | A triangle's angles add to 180°; an exterior angle equals the two far interior angles | Tear off the three corners and line them up on a straight line; draw the parallel through the top | Exterior angle with one unknown interior angle | AoPS Wiki: Triangle, Exterior angle |
| 03 | geo-03-pythagorean-theorem | a² + b² = c², and the common triples (3-4-5, 5-12-13, 8-15-17) with their multiples | Four copies of the right triangle rearranged inside a big square | A ladder against a wall (a 5-12-13 multiple) | AoPS Wiki: Pythagorean Theorem, Pythagorean triple |
| 04 | geo-04-similar-triangles | Same angles means same shape: sides scale by one factor, areas by its square | Shrink and grow a triangle; a shadow-and-pole picture | Height of a tree from its shadow | AoPS Wiki: Similarity (geometry) |
| 05 | geo-05-area-tricks | Same base and height means same area; split and rearrange shapes | Slide a triangle's top along a parallel line, area stays the same; cut a parallelogram into a rectangle | Area of a shaded triangle inside a rectangle | AoPS Wiki: Area |
| 06 | geo-06-circle-angles-and-tangents | An inscribed angle is half its arc; a tangent meets the radius at a right angle | Central vs inscribed angle on the same arc; a diameter makes a right angle | Angle from a tangent and a radius | AoPS Wiki: Inscribed angle, Tangent line |
| 07 | geo-07-coordinates-as-a-tool | Put the shape on a grid: lengths from differences, slopes, distance by Pythagoras | Points on a grid, a right triangle under a slanted segment | Distance between two points | AoPS Wiki: Cartesian plane, Distance formula |
| 08 | geo-08-draw-the-helpful-line | Strategy: add one line (a radius, a height, a diagonal, a parallel) to make a familiar shape | Three short pictures where one dashed line unlocks the problem | Rectangle in a circle of radius 13 with one side 10: the diagonal is a diameter, so the other side is 24 | AoPS Wiki: Angle chasing (and the pages above) |

## Part 2: step-by-step problem solving

Scenes follow the amc8-tutorial structure: The challenge, Strategy, Worked solution, Check another way,
Common mistake, Your turn (original), Recap. Each description links back to its concept video(s).

| # | Folder (suggested) | Problem | Uses | Answer | Source |
|---|---|---|---|---|---|
| 09 | geo-09-isosceles-angle-chase | 2014 AMC 8 #9 | geo-01, geo-02 | D (140) | 2014 AMC 8 Problem 9 (MAA) |
| 10 | geo-10-trapezoid-with-hidden-triples | 2011 AMC 8 #20 | geo-03, geo-08 | D (750) | 2011 AMC 8 Problem 20 (MAA) |
| 11 | geo-11-parallel-lines-area-ratio | 2018 AMC 8 #20 | geo-04, geo-05 | A (4/9) | 2018 AMC 8 Problem 20 (MAA) |
| 12 | geo-12-twelve-equal-arcs | 2014 AMC 8 #15 | geo-06 | C (90) | 2014 AMC 8 Problem 15 (MAA) |
| 13 | geo-13-find-the-missing-coordinate | 2024 AMC 8 #11 | geo-05, geo-07 | D (11) | 2024 AMC 8 Problem 11 (MAA) |
| 14 | geo-14-dented-quadrilateral | 2017 AMC 8 #18 | geo-03, geo-08 | B (24) | 2017 AMC 8 Problem 18 (MAA) |
| 15 | geo-15-two-tangents-kite | Original: two tangents from a point 13 from the center of a radius-5 circle; area of the kite | geo-03, geo-06, geo-08 | 60 | Original problem |
| 16 | geo-16-box-the-triangle | Original: area of a slanted triangle on a grid by boxing it in a rectangle | geo-05, geo-07 | worked in the video | Original problem |

## Status

- Plan written 2026-12-13. Batch 1 (geo-01 to 05) done 2026-12-13: all pass QA (2:20 to 2:25, −15.5 to −15.7 LUFS, peak −1.4 to −1.5).
- Batch 2 (geo-06 to 10) done 2026-12-13: all pass QA (2:21 to 2:51, −15.3 to −15.7 LUFS, peak −1.0 to −1.5).
- Next: gps-01 to 05 (see gps-plan.md), then batch 3 (geo-11 to 16).
- Status 2026-12-13 (session paused): geo-01 to 10 are rendered and pass QA, with out/ holding only mix.wav and the mp4. geo-11 to 16 aren't written yet; add them to tools/make_geo.py in the same format as geo-09 and geo-10.
- No commit, push or upload (the user decides). Playlist: "Geometry · Concepts, Strategies & Step-by-Step Problems".
- Problem videos link back to their concept videos by title (not URL) in the description.
