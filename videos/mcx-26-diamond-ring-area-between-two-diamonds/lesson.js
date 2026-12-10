window.LESSON = {
 "title": "Diamond Ring: Area Between Two Diamonds",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 26",
 "cover": true,
 "badge": "TOOL: Diamond area",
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
      "s": "SPRINT · PROBLEM 26",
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
      "s": "What is the area of the region between the graphs",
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
      "s": "of |x| + |y| = 6 and |x| + |y| = 3?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        212,
        500
       ],
       [
        688,
        500
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        450,
        262
       ],
       [
        450,
        738
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       706,
       500
      ],
      "s": "x",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       242
      ],
      "s": "y",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "poly",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ]
      ],
      "color": "rgba(74,127,224,.18)"
     },
     {
      "k": "curve",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ],
       [
        654,
        500
       ]
      ],
      "color": "#4a7fe0",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "poly",
      "pts": [
       [
        552,
        500
       ],
       [
        450,
        398
       ],
       [
        348,
        500
       ],
       [
        450,
        602
       ]
      ],
      "color": "#ffffff"
     },
     {
      "k": "curve",
      "pts": [
       [
        552,
        500
       ],
       [
        450,
        398
       ],
       [
        348,
        500
       ],
       [
        450,
        602
       ],
       [
        552,
        500
       ]
      ],
      "color": "#e05a4f",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       450,
       760
      ],
      "s": "area between = ?",
      "size": 44,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Area between two diamonds?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Each is a square on its corner",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: diamond area",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Area = 2k²",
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
      "s": "SPRINT · PROBLEM 26",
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
      "s": "What is the area of the region between the graphs",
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
      "s": "of |x| + |y| = 6 and |x| + |y| = 3?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        212,
        500
       ],
       [
        688,
        500
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        450,
        262
       ],
       [
        450,
        738
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       706,
       500
      ],
      "s": "x",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       242
      ],
      "s": "y",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "poly",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ]
      ],
      "color": "rgba(74,127,224,.18)",
      "show": 0
     },
     {
      "k": "curve",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ],
       [
        654,
        500
       ]
      ],
      "color": "#4a7fe0",
      "w": 4,
      "dash": null,
      "grow": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       676,
       524
      ],
      "s": "6",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       468,
       276
      ],
      "s": "6",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        246,
        500
       ],
       [
        654,
        500
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        450,
        296
       ],
       [
        450,
        704
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       520,
       745
      ],
      "s": "½ × 2k × 2k = 2k²",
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
     "text": "|x| + |y| = k → a diamond",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Corners k from the center → diagonals 2k",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Area = ½ × 2k × 2k = 2k²",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Big minus small",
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
      "s": "SPRINT · PROBLEM 26",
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
      "s": "What is the area of the region between the graphs",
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
      "s": "of |x| + |y| = 6 and |x| + |y| = 3?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        212,
        500
       ],
       [
        688,
        500
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        450,
        262
       ],
       [
        450,
        738
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       706,
       500
      ],
      "s": "x",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       242
      ],
      "s": "y",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "poly",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ]
      ],
      "color": "rgba(52,168,83,.28)"
     },
     {
      "k": "curve",
      "pts": [
       [
        654,
        500
       ],
       [
        450,
        296
       ],
       [
        246,
        500
       ],
       [
        450,
        704
       ],
       [
        654,
        500
       ]
      ],
      "color": "#4a7fe0",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "poly",
      "pts": [
       [
        552,
        500
       ],
       [
        450,
        398
       ],
       [
        348,
        500
       ],
       [
        450,
        602
       ]
      ],
      "color": "#ffffff",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        552,
        500
       ],
       [
        450,
        398
       ],
       [
        348,
        500
       ],
       [
        450,
        602
       ],
       [
        552,
        500
       ]
      ],
      "color": "#e05a4f",
      "w": 4,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       260
      ],
      "s": "big: 2 × 6² = 72",
      "size": 30,
      "color": "#4a7fe0",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       300
      ],
      "s": "small: 2 × 3² = 18",
      "size": 30,
      "color": "#e05a4f",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       520,
       745
      ],
      "s": "72 − 18 = 54",
      "size": 38,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Big: k = 6 → 2 × 36 = 72"
    },
    {
     "at": "s2",
     "text": "Small: k = 3 → 2 × 9 = 18"
    },
    {
     "at": "s3",
     "text": "72 − 18 = 54",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Double k → 4 × the area: 18 × 4 = 72 ✓",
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
     "text": "✗ 6 as the side → 6 reaches a corner",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Half of k → half the area? No: one fourth",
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
      "s": "What is the area of the region enclosed by",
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
      "s": "the graph of |x| + 2|y| = 4?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        212,
        500
       ],
       [
        688,
        500
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        450,
        262
       ],
       [
        450,
        738
       ]
      ],
      "color": "#b9b3c8",
      "w": 2,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       706,
       500
      ],
      "s": "x",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       242
      ],
      "s": "y",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "poly",
      "pts": [
       [
        586,
        500
       ],
       [
        450,
        432
       ],
       [
        314,
        500
       ],
       [
        450,
        568
       ]
      ],
      "color": "rgba(74,127,224,.18)",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        586,
        500
       ],
       [
        450,
        432
       ],
       [
        314,
        500
       ],
       [
        450,
        568
       ],
       [
        586,
        500
       ]
      ],
      "color": "#4a7fe0",
      "w": 4,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       608,
       524
      ],
      "s": "4",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       468,
       412
      ],
      "s": "2",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       520,
       745
      ],
      "s": "½ × 8 × 4 = 16",
      "size": 38,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Area inside |x| + 2|y| = 4?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Corners (±4, 0), (0, ±2) → diagonals 8 and 4"
    },
    {
     "at": "ans2",
     "text": "16",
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
     "text": "Absolute value sums → diamonds · ½ × diagonal × diagonal",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
