window.LESSON = {
 "title": "Matching Socks in the Dark",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 10",
 "cover": true,
 "badge": "TOOL: Count pairs",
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
      "s": "SPRINT · PROBLEM 10",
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
      "s": "A drawer holds 4 red and 6 blue socks. Two are",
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
      "s": "drawn at random. What is the probability",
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
      "s": "they match? Express as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       90.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       170.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       250.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       410.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       490.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       650.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       730.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       810.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       450,
       420
      ],
      "s": "grab 2 in the dark",
      "size": 40,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "match?  P = ?",
      "size": 64,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Grab 2 socks in the dark: P(match)?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "4 red · 6 blue",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: count pairs",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Pairs, not orders",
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
      "s": "SPRINT · PROBLEM 10",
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
      "s": "A drawer holds 4 red and 6 blue socks. Two are",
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
      "s": "drawn at random. What is the probability",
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
      "s": "they match? Express as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       90.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       170.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       250.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       410.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       490.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       650.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       730.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       810.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       40,
       380
      ],
      "s": "pair = group of 2 (order doesn't matter)",
      "size": 32,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       470
      ],
      "s": "pairs from n = n × (n − 1) ÷ 2",
      "size": 36,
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
      "s": "match = both red + both blue",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Order doesn't matter: a pair is a group of 2",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Pairs from n: n × (n − 1) ÷ 2",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Match = both red or both blue",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Matching pairs ÷ all pairs",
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
      "s": "SPRINT · PROBLEM 10",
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
      "s": "A drawer holds 4 red and 6 blue socks. Two are",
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
      "s": "drawn at random. What is the probability",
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
      "s": "they match? Express as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       90.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       170.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       250.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       410.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       490.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       650.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       730.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       810.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       40,
       360
      ],
      "s": "red: 4 × 3 ÷ 2 = 6",
      "size": 34,
      "color": "#e05a4f",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       430
      ],
      "s": "blue: 6 × 5 ÷ 2 = 15",
      "size": 34,
      "color": "#4a7fe0",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       500
      ],
      "s": "match: 21",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       580
      ],
      "s": "all: 10 × 9 ÷ 2 = 45",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       680
      ],
      "s": "21/45 = 7/15",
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
     "text": "Red pairs: 4 × 3 ÷ 2 = 6"
    },
    {
     "at": "s2",
     "text": "Blue pairs: 6 × 5 ÷ 2 = 15"
    },
    {
     "at": "s3",
     "text": "21 matching pairs"
    },
    {
     "at": "s4",
     "text": "All pairs: 10 × 9 ÷ 2 = 45"
    },
    {
     "at": "s5",
     "text": "21/45 = 7/15",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Check: 4/10 × 3/9 + 6/10 × 5/9 = 2/15 + 1/3 = 7/15 ✓",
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
     "text": "✗ 4/10 × 4/10 → the 1st sock is gone: 9 left",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Ordered on top, unordered below → same kind for both",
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
      "s": "A drawer holds 3 red and 5 blue socks. Two are",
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
      "s": "drawn. What is the probability they match?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       170.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       250.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       270
      ],
      "r": 30,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       410.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       490.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       650.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       730.0,
       270
      ],
      "r": 30,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       40,
       380
      ],
      "s": "match: 3 + 10 = 13",
      "size": 36,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       470
      ],
      "s": "all: 8 × 7 ÷ 2 = 28",
      "size": 36,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       580
      ],
      "s": "P = 13/28",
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
     "text": "3 red · 5 blue · P(match)?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Red 3 + blue 10 = 13 matching pairs"
    },
    {
     "at": "ans2",
     "text": "All 28 → 13/28",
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
     "text": "Matching pairs ÷ all pairs · simplify",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
