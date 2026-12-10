window.LESSON = {
 "title": "Climbing Digits: Strictly Increasing Numbers",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 6",
 "cover": true,
 "badge": "TOOL: Choose, then order",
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
      "s": "SPRINT · PROBLEM 6",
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
      "s": "How many three-digit numbers have strictly",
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
      "s": "increasing digits, like 147?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       290
      ],
      "s": "147  ✓  climbs",
      "size": 52,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       380
      ],
      "s": "174  ✗",
      "size": 52,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "how many?",
      "size": 70,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Digits that climb, like 147: how many 3-digit numbers?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Strictly increasing digits",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: choose, then order",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "One order per choice",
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
      "s": "SPRINT · PROBLEM 6",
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
      "s": "How many three-digit numbers have strictly",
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
      "s": "increasing digits, like 147?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       45,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "0",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       135,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       135,
       260
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "1",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       225,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       315,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       405,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       405,
       260
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "4",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       495,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       585,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "6",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       675,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       675,
       260
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "7",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       765,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "8",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       855,
       260
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       45,
       260
      ],
      "r": 36,
      "fill": "#e4e0ea",
      "text": "0",
      "stroke": "#b9b3c8",
      "lw": 4,
      "size": 34,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       45,
       326
      ],
      "s": "✗",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       440
      ],
      "s": "{1, 4, 7}  →  147 only",
      "size": 44,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       570
      ],
      "s": "count numbers = count choices",
      "size": 36,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "No 0: it would have to lead",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "3 different digits → exactly 1 increasing order",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Count the numbers = count the choices",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Choose 3 of the digits 1–9",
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
      "s": "SPRINT · PROBLEM 6",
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
      "s": "How many three-digit numbers have strictly",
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
      "s": "increasing digits, like 147?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       45,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "0",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       135,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       225,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       315,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       405,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       495,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       585,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "6",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       675,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       765,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "8",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       855,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       45,
       250
      ],
      "r": 36,
      "fill": "#e4e0ea",
      "text": "0",
      "stroke": "#b9b3c8",
      "lw": 4,
      "size": 34,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       45,
       316
      ],
      "s": "✗",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       400
      ],
      "s": "9 × 8 × 7 = 504 ordered",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       480
      ],
      "s": "each group counted 6 times",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       570
      ],
      "s": "504 ÷ 6 = 84",
      "size": 44,
      "color": "#6b3fc4",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       660
      ],
      "s": "84 numbers",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Choose 3 of the digits 1–9"
    },
    {
     "at": "s2",
     "text": "9 × 8 × 7 = 504 if order mattered"
    },
    {
     "at": "s3",
     "text": "Each group counted 6 times"
    },
    {
     "at": "s4",
     "text": "504 ÷ 6 = 84"
    },
    {
     "at": "s5",
     "text": "84 numbers",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Check: from {1, 2, 3, 4} → 4 groups, 4 numbers ✓",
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
     "text": "✗ 9 × 8 × 7 = 504 → counts every order; only 1 climbs",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Using 0 → 012 isn't a 3-digit number",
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
      "s": "How many three-digit numbers have strictly",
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
      "s": "decreasing digits, like 730?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       45,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "0",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       45,
       250
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "0",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       135,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       225,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       315,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       315,
       250
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "3",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       405,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       495,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       585,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "6",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       675,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "7",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       675,
       250
      ],
      "r": 36,
      "fill": "#fff4cc",
      "text": "7",
      "stroke": "#1a7f4b",
      "lw": 7,
      "size": 34,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       765,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "8",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "circle",
      "at": [
       855,
       250
      ],
      "r": 36,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 34
     },
     {
      "k": "label",
      "at": [
       40,
       420
      ],
      "s": "0 can go last → choose from 10",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       530
      ],
      "s": "10 × 9 × 8 ÷ 6 = 120",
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
     "text": "Strictly decreasing digits, like 730?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "0 allowed (only last) → choose 3 of 10"
    },
    {
     "at": "ans2",
     "text": "10 × 9 × 8 ÷ 6 = 120",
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
     "text": "One order works → just choose · ordered count ÷ number of orders",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
