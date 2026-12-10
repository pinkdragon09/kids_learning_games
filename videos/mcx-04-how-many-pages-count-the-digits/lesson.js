window.LESSON = {
 "title": "How Many Pages? Count the Digits",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 4",
 "cover": true,
 "badge": "TOOL: Break into cases",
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
      "s": "SPRINT · PROBLEM 4",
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
      "s": "Numbering a book's pages, starting at page 1,",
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
      "s": "uses 300 digits in all. How many pages?",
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
      "s": "page 7 → 1 digit",
      "size": 34,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       330
      ],
      "s": "page 70 → 2 digits",
      "size": 34,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       400
      ],
      "s": "page 100 → 3 digits",
      "size": 34,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "pages = ?",
      "size": 80,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "300 digits to number the pages: how many pages?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Starting at page 1 · 300 digits in all",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: break into cases",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Three kinds of page",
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
      "s": "SPRINT · PROBLEM 4",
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
      "s": "Numbering a book's pages, starting at page 1,",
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
      "s": "uses 300 digits in all. How many pages?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       40,
       300
      ],
      "w": 24.6,
      "h": 90,
      "text": null,
      "fill": "#4a7fe0",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       52.3,
       430
      ],
      "s": "1–9",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       52.3,
       270
      ],
      "s": "9 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       64.6,
       300
      ],
      "w": 492.0,
      "h": 90,
      "text": null,
      "fill": "#6b3fc4",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       310.6,
       430
      ],
      "s": "10–99",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       310.6,
       270
      ],
      "s": "180 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       556.6,
       300
      ],
      "w": 303.40000000000003,
      "h": 90,
      "text": null,
      "fill": "#f2b705",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       708.3000000000001,
       430
      ],
      "s": "100–…",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       708.3000000000001,
       270
      ],
      "s": "111 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "1–9: 9 pages × 1 digit",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "10–99: 90 pages × 2 digits",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "100 on: 3 digits each",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Spend the digit budget",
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
      "s": "SPRINT · PROBLEM 4",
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
      "s": "Numbering a book's pages, starting at page 1,",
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
      "s": "uses 300 digits in all. How many pages?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       40,
       300
      ],
      "w": 24.6,
      "h": 90,
      "text": null,
      "fill": "#4a7fe0",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       52.3,
       430
      ],
      "s": "1–9",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       52.3,
       270
      ],
      "s": "9 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       64.6,
       300
      ],
      "w": 492.0,
      "h": 90,
      "text": null,
      "fill": "#6b3fc4",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       310.6,
       430
      ],
      "s": "10–99",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       310.6,
       270
      ],
      "s": "180 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       556.6,
       300
      ],
      "w": 303.40000000000003,
      "h": 90,
      "text": null,
      "fill": "#f2b705",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       708.3000000000001,
       430
      ],
      "s": "100–136",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       708.3000000000001,
       270
      ],
      "s": "111 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       520
      ],
      "s": "189 used through page 99",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       590
      ],
      "s": "300 − 189 = 111 → 111 ÷ 3 = 37",
      "size": 34,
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
      "s": "99 + 37 = 136",
      "size": 42,
      "color": "#1a7f4b",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "90 × 2 = 180"
    },
    {
     "at": "s2",
     "text": "+ 9 = 189 through page 99"
    },
    {
     "at": "s3",
     "text": "300 − 189 = 111"
    },
    {
     "at": "s4",
     "text": "111 ÷ 3 = 37 pages"
    },
    {
     "at": "s5",
     "text": "99 + 37 = 136",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Check: 100–136 = 37 pages × 3 = 111 ✓",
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
     "text": "✗ 100 + 37 → page 100 is the first of the 37: 99 + 37",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 99 two-digit pages → 10–99 is 90 pages",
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
      "s": "Numbering a book's pages, starting at page 1,",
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
      "s": "uses 492 digits in all. How many pages?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       40,
       300
      ],
      "w": 15.0,
      "h": 90,
      "text": null,
      "fill": "#4a7fe0",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8
     },
     {
      "k": "label",
      "at": [
       47.5,
       430
      ],
      "s": "1–9",
      "size": 26,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       47.5,
       270
      ],
      "s": "9 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       55.0,
       300
      ],
      "w": 300.0,
      "h": 90,
      "text": null,
      "fill": "#6b3fc4",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8
     },
     {
      "k": "label",
      "at": [
       205.0,
       430
      ],
      "s": "10–99",
      "size": 26,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       205.0,
       270
      ],
      "s": "180 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       355.0,
       300
      ],
      "w": 505.0,
      "h": 90,
      "text": null,
      "fill": "#f2b705",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 8,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       607.5,
       430
      ],
      "s": "100–200",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       607.5,
       270
      ],
      "s": "303 digits",
      "size": 24,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       520
      ],
      "s": "492 − 189 = 303 → 303 ÷ 3 = 101",
      "size": 34,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       600
      ],
      "s": "99 + 101 = 200",
      "size": 42,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "492 digits → how many pages?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "492 − 189 = 303 · ÷ 3 = 101"
    },
    {
     "at": "ans2",
     "text": "99 + 101 = 200 pages",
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
     "text": "1-, 2-, 3-digit cases · subtract · divide · add to 99",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
