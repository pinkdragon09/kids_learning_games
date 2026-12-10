window.LESSON = {
 "title": "At Least One 7: Count the Opposite",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 7",
 "cover": true,
 "badge": "TOOL: Count the opposite",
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
      "s": "SPRINT · PROBLEM 7",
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
      "s": "How many four-digit numbers have at least",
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
      "s": "one digit equal to 7?",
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
      "s": "1007 · 7777 · 3170 · 9873 …",
      "size": 34,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       350
      ],
      "s": "one 7? two? three? which spot?",
      "size": 32,
      "color": "#5f5a70",
      "align": "left"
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
     "text": "4-digit numbers with at least one 7?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Direct counting is a mess",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: count the opposite",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "At least one = all − none",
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
      "s": "SPRINT · PROBLEM 7",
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
      "s": "How many four-digit numbers have at least",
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
      "s": "one digit equal to 7?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       60,
       230
      ],
      "w": 780,
      "h": 130,
      "text": null,
      "fill": "#ece4fb",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 16,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       295
      ],
      "s": "all 4-digit numbers: 9000",
      "size": 38,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       60,
       400
      ],
      "w": 500,
      "h": 110,
      "text": "no 7",
      "fill": "#e4e0ea",
      "size": 36,
      "tc": "#2a2440",
      "stroke": false,
      "r": 16,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       400
      ],
      "w": 260,
      "h": 110,
      "text": "at least one 7",
      "fill": "#cdeedb",
      "size": 28,
      "tc": "#1a7f4b",
      "stroke": false,
      "r": 16,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       600
      ],
      "s": "count the easy side: no 7",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "At least one ↔ none",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "1000–9999: 9000 numbers",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "No 7: count choices per digit",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Count the numbers with no 7",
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
      "s": "SPRINT · PROBLEM 7",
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
      "s": "How many four-digit numbers have at least",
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
      "s": "one digit equal to 7?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       25,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "8",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       95,
       425
      ],
      "s": "not 0, not 7",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       190.0,
       330
      ],
      "s": "×",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       215,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       285,
       425
      ],
      "s": "not 7",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       380.0,
       330
      ],
      "s": "×",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       405,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       475,
       425
      ],
      "s": "not 7",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       570.0,
       330
      ],
      "s": "×",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       595,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       665,
       425
      ],
      "s": "not 7",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       530
      ],
      "s": "8 × 9 × 9 × 9 = 5832",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       610
      ],
      "s": "9000 − 5832",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       690
      ],
      "s": "= 3168",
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
     "text": "1st digit: 8 choices (not 0, not 7)"
    },
    {
     "at": "s2",
     "text": "Others: 9 choices each"
    },
    {
     "at": "s3",
     "text": "8 × 9 × 9 × 9 = 5832 with no 7"
    },
    {
     "at": "s4",
     "text": "9000 − 5832"
    },
    {
     "at": "s5",
     "text": "3168 with at least one 7",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Every number has a 7 or doesn't → the two counts total 9000",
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
     "text": "✗ 9 choices for the 1st digit → not 0 and not 7: 8",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Add one 7 per spot → double counts 7s",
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
      "s": "How many three-digit numbers have at least",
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
      "s": "one digit equal to 5?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       120,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "8",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       190,
       425
      ],
      "s": "not 0, not 5",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       320.0,
       330
      ],
      "s": "×",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       380,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       425
      ],
      "s": "not 5",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       580.0,
       330
      ],
      "s": "×",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       640,
       270
      ],
      "w": 140,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 56,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       710,
       425
      ],
      "s": "not 5",
      "size": 22,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       540
      ],
      "s": "900 − 8 × 9 × 9 = 900 − 648",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       630
      ],
      "s": "= 252",
      "size": 46,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "3-digit numbers with at least one 5?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "900 total · 8 × 9 × 9 = 648 with no 5"
    },
    {
     "at": "ans2",
     "text": "900 − 648 = 252",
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
     "text": "At least one → count none · subtract from the total",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
