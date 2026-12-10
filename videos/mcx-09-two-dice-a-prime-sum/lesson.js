window.LESSON = {
 "title": "Two Dice, a Prime Sum",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 9",
 "cover": true,
 "badge": "TOOL: Make a 6×6 table",
 "cta": {
  "top": "Watch the one-minute Short · practice free",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 196,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 9",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Two fair six-sided dice are rolled. What is",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "the probability that the sum is prime?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       320
      ],
      "s": "roll 1 and 5 → sum 6",
      "size": 50,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       430
      ],
      "s": "prime?",
      "size": 60,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       590
      ],
      "s": "P = ?",
      "size": 70,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Two dice: P(sum is prime)?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "A table turns it into counting",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: make a 6×6 table",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "36 equally likely cells",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 196,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 9",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Two fair six-sided dice are rolled. What is",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "the probability that the sum is prime?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       200,
       240
      ],
      "s": "+",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       280,
       240
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       300
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       346,
       240
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       366
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       412,
       240
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       432
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       478,
       240
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       498
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       544,
       240
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       564
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       610,
       240
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       220,
       630
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "2",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       250,
       720
      ],
      "s": "primes: 2, 3, 5, 7, 11",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "6 × 6 = 36 equally likely outcomes",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Sums 2–12 · primes: 2, 3, 5, 7, 11",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "P = favorable ÷ 36, then simplify",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Shade the prime sums",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 196,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 9",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Two fair six-sided dice are rolled. What is",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "the probability that the sum is prime?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       200,
       240
      ],
      "s": "+",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       280,
       240
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       300
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       346,
       240
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       366
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       412,
       240
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       432
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       478,
       240
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       498
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       544,
       240
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       564
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       610,
       240
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       630
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       250,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "2",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "2",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       514,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       448,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       382,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       250,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "7",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       316,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "11",
      "fill": "#cdeedb",
      "size": 24,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "label",
      "at": [
       160,
       720
      ],
      "s": "1 + 2 + 4 + 6 + 2 = 15 → 15/36 = 5/12",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Fill in sums · shade the primes"
    },
    {
     "at": "s2",
     "text": "2: 1 · 3: 2 · 5: 4"
    },
    {
     "at": "s3",
     "text": "7: 6 · 11: 2"
    },
    {
     "at": "s4",
     "text": "1 + 2 + 4 + 6 + 2 = 15"
    },
    {
     "at": "s5",
     "text": "15/36 = 5/12",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "3 + 4 and 4 + 3 are different cells → all 36 equally likely",
     "kind": "note"
    }
   ],
   "from": "s1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ 9 is prime → 9 = 3 × 3",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 11 equally likely sums → 7 is 6× as likely as 2",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "YOUR TURN",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Two fair dice are rolled. What is the",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "probability that the product is even?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       200,
       240
      ],
      "s": "×",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       280,
       240
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       300
      ],
      "s": "1",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       346,
       240
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       366
      ],
      "s": "2",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       412,
       240
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       432
      ],
      "s": "3",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       478,
       240
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       498
      ],
      "s": "4",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       544,
       240
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       564
      ],
      "s": "5",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       610,
       240
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       220,
       630
      ],
      "s": "6",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       250,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "1",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "1",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       316,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "2",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       448,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       580,
       270
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "2",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       336
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "3",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       316,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "9",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       448,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "15",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "15",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       580,
       402
      ],
      "w": 60,
      "h": 60,
      "text": "18",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "4",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "8",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "16",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "20",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       468
      ],
      "w": 60,
      "h": 60,
      "text": "24",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "5",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       316,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "10",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "15",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "15",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       448,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "20",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "25",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "25",
      "fill": "#f6d6d0",
      "size": 24,
      "tc": "#b3402e",
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       580,
       534
      ],
      "w": 60,
      "h": 60,
      "text": "30",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       250,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "6",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       316,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "12",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       382,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "18",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       448,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "24",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       514,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "30",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       580,
       600
      ],
      "w": 60,
      "h": 60,
      "text": "36",
      "fill": "#ffffff",
      "size": 24,
      "tc": "#2a2440",
      "stroke": "#d8cfb8",
      "r": 8
     },
     {
      "k": "label",
      "at": [
       130,
       720
      ],
      "s": "odd: 3 × 3 = 9 → P(even) = 1 − 9/36 = 3/4",
      "size": 28,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Two dice: P(product is even)?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Odd only if both odd: 3 × 3 = 9 cells"
    },
    {
     "at": "ans2",
     "text": "1 − 9/36 = 3/4",
     "kind": "answer"
    }
   ],
   "from": "try"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "Make the table · shade · count · ÷ 36 · simplify",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
