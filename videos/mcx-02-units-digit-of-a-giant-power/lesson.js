window.LESSON = {
 "title": "Units Digit of a Giant Power",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 2",
 "cover": true,
 "badge": "TOOL: Find the cycle",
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
      "h": 108,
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
      "s": "SPRINT · PROBLEM 2",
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
      "s": "Units digit of  7²⁰²⁷ + 3²⁰²⁷ ?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       250
      ],
      "s": "7²⁰²⁷ has 1,700+ digits",
      "size": 34,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       460
      ],
      "s": "…?",
      "size": 110,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "7²⁰²⁷ has 1,700+ digits · we only need the last",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Units digit of 7²⁰²⁷ + 3²⁰²⁷?",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: find the cycle",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Units digits repeat",
   "diagram": {
    "w": 900,
    "h": 620,
    "parts": [
     {
      "k": "label",
      "at": [
       40,
       60
      ],
      "s": "only units digits multiply:",
      "size": 30,
      "color": "#5f5a70",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       130
      ],
      "s": "…7 × …7 = …9",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       230
      ],
      "s": "1st",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       485,
       230
      ],
      "s": "2nd",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       630,
       230
      ],
      "s": "3rd",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       775,
       230
      ],
      "s": "4th",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       310
      ],
      "s": "7ⁿ ends in",
      "size": 30,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       340,
       310
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       485,
       310
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       630,
       310
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       775,
       310
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       430
      ],
      "s": "3ⁿ ends in",
      "size": 30,
      "color": "#2a2440",
      "align": "left",
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       340,
       430
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       485,
       430
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       630,
       430
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       775,
       430
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Only units digits matter in a product",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "7ⁿ: 7, 9, 3, 1, repeat",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "3ⁿ: 3, 9, 7, 1 · cycle length 4",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Use the remainder",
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
      "h": 108,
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
      "s": "SPRINT · PROBLEM 2",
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
      "s": "Units digit of  7²⁰²⁷ + 3²⁰²⁷ ?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       190
      ],
      "s": "2027 ÷ 4",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       250,
       190
      ],
      "s": "= 506 R 3  → 3rd spot",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       290
      ],
      "s": "7ⁿ ends in",
      "size": 30,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       340,
       290
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       485,
       290
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       630,
       290
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       775,
       290
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       630,
       290
      ],
      "r": 50,
      "fill": null,
      "text": null,
      "stroke": "#1a7f4b",
      "lw": 7,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       410
      ],
      "s": "3ⁿ ends in",
      "size": 30,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       340,
       410
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       485,
       410
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       630,
       410
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       775,
       410
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       630,
       410
      ],
      "r": 50,
      "fill": null,
      "text": null,
      "stroke": "#1a7f4b",
      "lw": 7,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       600
      ],
      "s": "3 + 7 = 10",
      "size": 42,
      "color": "#2a2440",
      "align": "left",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       40,
       680
      ],
      "s": "units digit: 0",
      "size": 42,
      "color": "#1a7f4b",
      "align": "left",
      "show": 5
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "2027 ÷ 4"
    },
    {
     "at": "s2",
     "text": "= 506 R 3 → 3rd spot"
    },
    {
     "at": "s3",
     "text": "7²⁰²⁷ ends in 3"
    },
    {
     "at": "s4",
     "text": "3²⁰²⁷ ends in 7"
    },
    {
     "at": "s5",
     "text": "3 + 7 = 10"
    },
    {
     "at": "s6",
     "text": "Units digit: 0",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Why the remainder works",
   "items": [
    {
     "at": "why",
     "text": "Every 4 steps both cycles return to 1 → only the remainder matters",
     "kind": "good"
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Remainder 0 = 1st spot → it's the 4th spot",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Answer 10 → one digit: 0",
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
      "h": 108,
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
      "s": "Units digit of  2²⁰²⁷ ?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       340,
       200
      ],
      "s": "1st",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       485,
       200
      ],
      "s": "2nd",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       630,
       200
      ],
      "s": "3rd",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       775,
       200
      ],
      "s": "4th",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       280
      ],
      "s": "2ⁿ ends in",
      "size": 30,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       340,
       280
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       485,
       280
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       630,
       280
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "8",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       775,
       280
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "6",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       630,
       280
      ],
      "r": 50,
      "fill": null,
      "text": null,
      "stroke": "#1a7f4b",
      "lw": 7,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       470
      ],
      "s": "2027 ÷ 4 = 506 R 3",
      "size": 38,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       570
      ],
      "s": "units digit: 8",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Units digit of 2²⁰²⁷?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "2, 4, 8, 6 · remainder 3 → 3rd spot"
    },
    {
     "at": "ans2",
     "text": "8",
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
     "text": "Find the cycle · divide the exponent by its length · the remainder picks the spot",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
