window.LESSON = {
 "title": "BANANA: No Two A's Together",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 23",
 "cover": true,
 "badge": "TOOL: Gaps method",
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
      "s": "SPRINT · PROBLEM 23",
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
      "s": "How many arrangements of the letters in BANANA",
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
      "s": "have no two A's next to each other?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       330
      ],
      "s": "B A N A N A",
      "size": 64,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       430
      ],
      "s": "no two A's side by side",
      "size": 34,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "how many ways?",
      "size": 56,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "BANANA, no two A's touching: how many?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Build only the good ones",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: gaps method",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Gaps keep letters apart",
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
      "s": "SPRINT · PROBLEM 23",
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
      "s": "How many arrangements of the letters in BANANA",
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
      "s": "have no two A's next to each other?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       270
      ],
      "s": "A A A · N N · B",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       200.0,
       380
      ],
      "w": 80,
      "h": 80,
      "text": "B",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       380.0,
       380
      ],
      "w": 80,
      "h": 80,
      "text": "N",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       560.0,
       380
      ],
      "w": 80,
      "h": 80,
      "text": "N",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       150,
       430
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       150,
       416
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       330,
       430
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       510,
       430
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       510,
       416
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       690,
       430
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       690,
       416
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       540
      ],
      "s": "one A per gap → never touching",
      "size": 32,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "3 A's · 2 N's · 1 B",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Arrange B, N, N first → gaps",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "At most one A per gap",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Orders × gap choices",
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
      "s": "SPRINT · PROBLEM 23",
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
      "s": "How many arrangements of the letters in BANANA",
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
      "s": "have no two A's next to each other?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       260
      ],
      "s": "BNN · NBN · NNB → 3 orders",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       200.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "B",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10
     },
     {
      "k": "rect",
      "at": [
       380.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "N",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10
     },
     {
      "k": "rect",
      "at": [
       560.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "N",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10
     },
     {
      "k": "label",
      "at": [
       150,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       150,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       330,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       330,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       510,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       690,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       690,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       520
      ],
      "s": "4 gaps, choose 3: C(4, 3) = 4",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       600
      ],
      "s": "3 × 4 = 12",
      "size": 42,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "B, N, N → 3 orders"
    },
    {
     "at": "s2",
     "text": "_ B _ N _ N _ → 4 gaps"
    },
    {
     "at": "s3",
     "text": "Choose 3 gaps: C(4, 3) = 4"
    },
    {
     "at": "s4",
     "text": "3 × 4 = 12",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "A's in different gaps never touch",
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
     "text": "✗ All 60 arrangements → many have A's together",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Two different N's → swapping changes nothing",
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
      "s": "How many arrangements of A, A, A, B, C, D",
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
      "s": "have no two A's next to each other?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       260
      ],
      "s": "B, C, D → 6 orders",
      "size": 36,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       200.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "B",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       380.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "C",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       560.0,
       360
      ],
      "w": 80,
      "h": 80,
      "text": "D",
      "fill": "#ffffff",
      "size": 44,
      "tc": "#2a2440",
      "stroke": "#6b3fc4",
      "r": 10,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       150,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       150,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       330,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       510,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       510,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       690,
       410
      ],
      "s": "_",
      "size": 56,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       690,
       396
      ],
      "r": 30,
      "fill": "#fff4cc",
      "text": "A",
      "stroke": "#f2b705",
      "lw": 4,
      "size": 34,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       520
      ],
      "s": "6 × C(4, 3) = 6 × 4 = 24",
      "size": 36,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "A, A, A, B, C, D: no two A's together?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "6 orders · 4 gaps each"
    },
    {
     "at": "ans2",
     "text": "6 × 4 = 24",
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
     "text": "Arrange the others · count gaps · choose gaps",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
