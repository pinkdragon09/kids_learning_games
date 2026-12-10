# MATHCOUNTS-style Sprint Challenge: problem-solving series (design)

15 landscape tutorials plus 15 matching Shorts. Each one works a hard Sprint Round problem
(the #16 to #30 kind) step by step.

## Sources and copyright

- Topics and tools come from Alice's MATHCOUNTS folder (`Alice_gd/Alice_mathcount`):
  - Tryout 1 topic map: Tryout 1 was the 2027 School Sprint Round, and Alice scored 13/30.
  - `Alice_problem_solving_playbook.md`: the 8-tool toolbox and the facts card.
  - Booster Set 1.
- The official MATHCOUNTS PDFs (handbook, sample and past rounds) are **copyrighted**. Never
  show or read their problem text. **All 15 problems below are original.** Every answer,
  including the Your-turn answers, was brute-force checked on Dec 9, 2026
  (`scratchpad/mc/verify.py`).

## Format (same as Circuit Lab and Anatomy)

| Piece | Anatomy | MATHCOUNTS |
|---|---|---|
| Landscape tutorial, 1920×1080, about 2 min, 6 chapters | `apx-NN` | `mcx-01` to `mcx-15` |
| Matching Short, 1080×1920, about 45 s, same problem | `aps-NN` | `mcs-01` to `mcs-15` (same NN) |
| Generator | `tools/make_apx2.py` | new `tools/make_mcx.py` |

### Script and scenes

- **Tutorial lines:**
  - hook, hook_2, q, strat (name the **tool** from the playbook), k1 to k3, s1 to s7, why, m1, m2 (trap words, answer form), try, pause (5 s), ans1 to ans2, recap, cta.
  - Chapters: The challenge / Key idea / Worked solution / Common mistakes / Your turn / Recap.
- **Short lines:**
  - hook, plan, s1 to s4, pause (4 s), answer, cta.
  - Banner: "Can you solve it?" Custom thumbnail from `make_thumb.py`.
- **On screen:** show the problem text on screen the whole time, the way a Sprint sheet looks, and write the math on screen as it is worked: 2⁴ × 3 × 5, 1/6 + 1/3 − 1/4, a grid with the blocked dot, the ladder triangle. Put a tool badge in the corner (for example "Count the opposite").
- **Pause frames:** must not show the answer.

### Narration and metadata

- **Narration:** Helen voice clone. Each line has 25 words or fewer. Spell every number and symbol as words: "two to the four times three times five", "one sixth plus one third minus one fourth", "a hundred minus twenty five pi". Use a "Now," lead-in where the first word drops. Avoid "ninths".
- **youtube.json:**
  - Title: `<problem title> | MATHCOUNTS-style Sprint Problem`. The Short also gets `#Shorts`. No < or >.
  - First description line: "Competition math (MATHCOUNTS-style Sprint Round practice, grades 6 to 8)."
  - Include the line "Original practice problem. Not affiliated with or endorsed by the MATHCOUNTS Foundation."
  - Include the Helen line, and set `containsSyntheticMedia: true`.
  - Link: Algebra Arcade `https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/` as "more free practice".
  - No SciOly level label: do not add mcx or mcs to `PREFIX_LEVELS`, or make `label()` skip them.
- **Playlist:** a new "MATHCOUNTS-style Sprint Challenge" playlist. It is created only when the user OKs it at upload time.

## The 15 problems

| NN | Title (tutorial; the Short uses the part before the colon) | Tool | The challenge and worked solution | Your turn (pause) |
|---|---|---|---|---|
| **Batch 1: Number sense** | | | | |
| 01 | Exactly 16 Divisors: Find the Smallest | Divisor formula | Least positive integer with exactly 16 divisors. Write 16 as products: 16, 8×2, 4×4, 4×2×2, 2×2×2×2. Give the biggest exponent to the smallest prime: 2¹⁵, 2⁷×3 = 384, 2³×3³ = 216, 2³×3×5 = **120**, 2×3×5×7 = 210 | Exactly 18 divisors: **180** (2²×3²×5) |
| 02 | Units Digit of a Giant Power | Find the cycle | Units digit of 7²⁰²⁷ + 3²⁰²⁷. The 7s cycle 7, 9, 3, 1 and the 3s cycle 3, 9, 7, 1. 2027 = 4×506 + 3, so take the 3rd term of each: 3 + 7 = 10, units digit **0** | Units digit of 2²⁰²⁷: **8** |
| 03 | The Remainder Riddle | LCM plus one | Smallest positive n that leaves remainder 1 when divided by 2, 3, 4, 5 or 6, and is divisible by 7. n − 1 is a multiple of LCM 60, so n = 61, 121, 181, 241, **301** (= 7×43) | Remainder 2 when divided by 3, 4 or 5, and divisible by 7: **182** |
| 04 | How Many Pages? Count the Digits | Break into cases | Numbering a book's pages used 300 digits. Pages 1–9 use 9 digits and pages 10–99 use 180, for 189. That leaves 111 digits for 3-digit pages: 111 ÷ 3 = 37 pages. 99 + 37 = **136** | 492 digits: **200** pages |
| 05 | The Percent Trap: Up 25%, Down How Much? | Pick 100 | A price rises 25%. By what percent must it fall to get back? Start at 100. It rises to 125, and must drop 25 out of 125 = **20%**, not 25% | Up 20%, then down 20%: the final price is **96%** of the start (a 4% loss) |
| **Batch 2: Counting and probability** | | | | |
| 06 | Climbing Digits: Strictly Increasing Numbers | Choose, then order | How many 3-digit numbers have strictly increasing digits (like 147)? 0 can't be used, so choose any 3 of the digits 1–9. Each choice has exactly one increasing order: C(9,3) = **84** | Strictly decreasing digits (0 is allowed now, as the last digit): C(10,3) = **120** |
| 07 | At Least One 7: Count the Opposite | Count the opposite | How many 4-digit numbers have at least one digit 7? All 4-digit numbers: 9000. Numbers with no 7: 8×9×9×9 = 5832. 9000 − 5832 = **3168** | 3-digit numbers with at least one 5: 900 − 648 = **252** |
| 08 | Grid Paths with a Puddle | Count the opposite + multiply | Moving only right or up on a 4×4 block grid from corner to corner, avoiding the center point (2,2). All paths: C(8,4) = 70. Paths through the center: 6×6 = 36. 70 − 36 = **34** (also show the add-the-corners grid) | 3×3 grid avoiding (1,1): 20 − 12 = **8** |
| 09 | Two Dice, a Prime Sum | Make a 6×6 table | P(sum is prime). Sums 2, 3, 5, 7, 11 occur 1 + 2 + 4 + 6 + 2 = 15 ways out of 36 = **5/12**. Trap: 1 is not prime, and 9 is not prime | P(product is even) = 1 − 9/36 = **3/4** |
| 10 | Matching Socks in the Dark | Count pairs | A drawer holds 4 red and 6 blue socks. Draw 2. P(same color) = (C(4,2) + C(6,2)) ÷ C(10,2) = (6 + 15) ÷ 45 = **7/15** | 3 red and 5 blue: (3 + 10) ÷ 28 = **13/28** |
| **Batch 3: Rates, algebra and geometry** | | | | |
| 11 | Two Hoses and a Drain | Add the rates | Hose A fills a pool in 6 h and hose B in 3 h. A drain empties it in 4 h. With all three open: 1/6 + 1/3 − 1/4 = 3/12 = 1/4 pool per hour, so **4 hours** | A in 4 h, B in 12 h, drain 6 h: **6 hours** |
| 12 | The Average Speed Trap | Total distance ÷ total time | You drive there at 30 mph and back at 60 mph. Pick a distance of 60 miles: 2 h there and 1 h back, so 120 miles in 3 h = **40 mph**, not 45 | 40 mph up, 60 mph down: **48 mph** |
| 13 | The Sliding Ladder | Pythagorean triples | A 13-ft ladder stands with its foot 5 ft from the wall, so its top is 12 ft up (5-12-13). The foot slides out to 12 ft, so the top falls to 5 ft. It slid down **7 ft** | 25-ft ladder, foot 7 ft from the wall, slides out to 15 ft: the top falls from 24 to 20, so **4 ft** |
| 14 | Four Quarter Circles in a Square | Whole minus parts | A square with side 10 has a quarter circle of radius 5 at each corner. The four quarters make one full circle, with area 25π. Area left: **100 − 25π** (the answer form "in terms of π") | A square with side 8 and its inscribed circle: the corner area is **64 − 16π** |
| 15 | Polygon Detective: Angles to Diagonals | Exterior angles | Each interior angle is 150°, so each exterior angle is 30°. 360 ÷ 30 = 12 sides. Diagonals: 12 × 9 ÷ 2 = **54** | Interior angle 144°: 10 sides, **35** diagonals |

## Build and QA order

1. **Wait:** start only after Anatomy is finished (batch 3 TTS and the aps-19 re-render), because TTS runs one job at a time.
2. **Build:** one batch of 5 at a time. Run TTS and ASR on every line, then the timeline, stills (check the pause frames) and the render.
3. **Report:** message the QA session after each batch. QA checks loudness, chapters, metadata, opening and pause frames, and re-checks the math.
4. **Hold:** nothing is committed, pushed or uploaded until the user asks.
5. **Upload waves (later):** wave 1 = the 15 tutorials, wave 2 = the 15 Shorts.

## Set 2: tougher problems (16 to 30), added Dec 10, 2026

The user asked for more, tougher problems, at the level of Sprint problems #26 to #30 and Chapter rounds.
- Same format, file prefixes (`mcx-16`… and `mcs-16`…) and rules as Set 1.
- All the lessons from Set 1 apply:
  - "Now," starts at most 1 line in 5.
  - The Short pauses one real step before the answer.
  - `captions.srt` for each folder.
  - CTA variants.
- Every answer below, including the Your-turn answers, was brute-force checked (`scratchpad/mc/verify2.py`).

| NN | Title (tutorial; the Short uses the part before the colon) | Tool | The challenge and worked solution | Your turn (pause) |
|---|---|---|---|---|
| **Batch 4: Number theory** | | | | |
| 16 | Zeros at the End of 2027!: Count the Fives | Count the fives | How many zeros end 2027! (2027 factorial)? Each zero needs a 2 and a 5, and there are fewer 5s. 2027÷5 = 405, ÷25 = 81, ÷125 = 16, ÷625 = 3 (round down each time). 405 + 81 + 16 + 3 = **505** | 125!: 25 + 5 + 1 = **31** |
| 17 | Square Divisors: Halve the Exponents | Even exponents | How many positive divisors of 3600 are perfect squares? 3600 = 2⁴ × 3² × 5². A square divisor uses even exponents: 2 has three choices (0, 2, 4), and 3 and 5 have two each (0, 2). 3 × 2 × 2 = **12** | 720 = 2⁴ × 3² × 5: 3 × 2 × 1 = **6** |
| 18 | Remainder of 2¹⁰⁰ ÷ 7: Find the Cycle | Find the cycle | Powers of 2 mod 7 go 2, 4, 1, then repeat every 3. 100 = 3 × 33 + 1, so 2¹⁰⁰ leaves the same remainder as 2¹: **2** | 3¹⁰⁰ ÷ 7: the cycle is 3, 2, 6, 4, 5, 1, and 100 = 6 × 16 + 4, so the remainder is **4** |
| 19 | Multiples of 3 or 5: Don't Count Twice | Inclusion-exclusion + series | Sum of all positive integers below 100 that are multiples of 3 or 5. Multiples of 3: 3 × (1 + … + 33) = 1683. Multiples of 5: 5 × (1 + … + 19) = 950. Subtract multiples of 15 (counted twice): 15 × (1 + … + 6) = 315. 1683 + 950 − 315 = **2318** | Multiples of 4 or 6 from 1 to 100: 1300 + 816 − 432 = **1684** |
| 20 | Three in a Row: Product Is 16 Times the Sum | Factor and cancel | Three consecutive positive integers n, n + 1, n + 2. Their product is 16 times their sum. The sum is 3(n + 1), so n(n + 1)(n + 2) = 48(n + 1), which gives n(n + 2) = 48 and n = 6. The sum is 6 + 7 + 8 = **21** | Product = 8 × sum: n(n + 2) = 24, n = 4, sum **15** |
| **Batch 5: Counting and probability** | | | | |
| 21 | Three Clubs Venn: Exactly One | Find the middle first | 120 students: 20 in no club. Band 50, chorus 45, orchestra 40. Band and chorus 20, band and orchestra 15, chorus and orchestra 12 (pairs include all three). 100 = 135 − 47 + T, so T = 12. Exactly one = 135 − 2 × 47 + 3 × 12 = **77** (check by filling in the regions: 27 + 25 + 25) | Exactly two: 47 − 3 × 12 = **11** |
| 22 | Triangles from Two Parallel Lines | Count the opposite | 5 points on one line and 4 on a parallel line. All triples: C(9,3) = 84. Subtract the triples that lie on one line: C(5,3) + C(4,3) = 10 + 4. 84 − 14 = **70** | 6 and 3 points: 84 − 20 − 1 = **63** |
| 23 | BANANA: No Two A's Together | Gaps method | Arrange B, N, N first: 3 ways. They make 4 gaps (_B_N_N_), and the three A's go in 3 different gaps: C(4,3) = 4. 3 × 4 = **12** | A, A, A, B, C, D with no two A's together: 6 × 4 = **24** |
| 24 | First to Roll a Six | Infinite repeat (geometric) | Amy and Ben take turns rolling a die, and Amy goes first. The first to roll a 6 wins. P = 1/6 + (5/6)²(1/6) + … The game "restarts" after two misses: P = (1/6) ÷ (1 − 25/36) = **6/11** | The same game with a coin, first to flip heads: **2/3** |
| 25 | Digit Sum 10: Stars and Bars | Stars and bars, minus overflow | How many positive integers below 1000 have digit sum 10? Write each as three digits a b c (leading zeros allowed), so a + b + c = 10: C(12,2) = 66. Remove the 3 cases where one "digit" is 10: **63** | Digit sum 5: C(7,2) = **21** (no overflow possible) |
| **Batch 6: Algebra and geometry** | | | | |
| 26 | Diamond Ring: Area Between Two Diamonds | Diamond area = 2k² | The region between \|x\| + \|y\| = 6 and \|x\| + \|y\| = 3. Diamond area is 2k²: 72 − 18 = **54** | \|x\| + 2\|y\| = 4: diagonals 8 and 4, area **16** |
| 27 | Rectangle from Diagonal and Perimeter | Square the sum | A rectangle has diagonal 25 and perimeter 62. a + b = 31 and a² + b² = 625. (a + b)² = 961 = 625 + 2ab, so 2ab = 336 and the area ab = **168**. No need to find a and b (they are 7 and 24) | Diagonal 10, perimeter 28: **48** |
| 28 | Circle Inside a Right Triangle | Area two ways | The 9-12-15 right triangle has area 54. The incircle splits it into 3 triangles, so area = r × (half the perimeter) = r × 18. r = **3**. Shortcut for right triangles: r = (a + b − c) ÷ 2 | 5-12-13: r = **2** |
| 29 | When Do the Clock Hands Meet After 3:00? | Relative speed | The minute hand moves 6° per minute and the hour hand 0.5°. At 3:00 they are 90° apart, and the gap closes at 5.5° per minute. 90 ÷ 5.5 = **180/11 = 16 4/11 minutes** after 3 | After 4:00: **240/11 = 21 9/11 minutes** |
| 30 | Acid Mixture: How Much Pure Acid? | Track the pure part | 20 L of 30% acid has 6 L of acid. Add x L of pure acid: 6 + x = 0.5(20 + x), so x = **8 L** | Water to dilute 10 L of 40% acid to 25%: 4 = 0.25(10 + x), x = **6 L** |

Build order after Set 1: batch 4 (16–20), then 5 (21–25), then 6 (26–30). Build, QA and hold rules are the same as Set 1.
