window.LESSON = {
 "title": "Triangles from Two Parallel Lines",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 22",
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
      "s": "SPRINT · PROBLEM 22",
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
      "s": "Five points lie on one line, and four points lie",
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
      "s": "on a parallel line. How many triangles have all",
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
      "s": "three vertices among these nine points?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        320
       ],
       [
        810,
        320
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        520
       ],
       [
        810,
        520
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       210.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       450.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       690.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       270.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       390.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       510.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       630.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "poly",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ]
      ],
      "color": "rgba(52,168,83,.25)"
     },
     {
      "k": "curve",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ],
       [
        330.0,
        320
       ]
      ],
      "color": "#1a7f4b",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       450,
       640
      ],
      "s": "how many triangles?",
      "size": 52,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "9 dots on 2 parallel lines: how many triangles?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "A few triples are flat",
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
   "head": "Flat triples don't count",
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
      "s": "SPRINT · PROBLEM 22",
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
      "s": "Five points lie on one line, and four points lie",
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
      "s": "on a parallel line. How many triangles have all",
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
      "s": "three vertices among these nine points?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        320
       ],
       [
        810,
        320
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        520
       ],
       [
        810,
        520
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       210.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       450.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       690.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       270.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       390.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       510.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       630.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "poly",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ]
      ],
      "color": "rgba(52,168,83,.25)",
      "show": 0
     },
     {
      "k": "curve",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ],
       [
        330.0,
        320
       ]
      ],
      "color": "#1a7f4b",
      "w": 4,
      "dash": null,
      "grow": null,
      "show": 0
     },
     {
      "k": "curve",
      "pts": [
       [
        190.0,
        290
       ],
       [
        470.0,
        290
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       330.0,
       260
      ],
      "s": "flat ✗",
      "size": 26,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       660
      ],
      "s": "C(9, 3): order doesn't matter",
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
     "text": "3 points → triangle, unless on one line",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Choose 3 of 9: C(9, 3)",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Bad triples: all top or all bottom",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "All triples minus flat ones",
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
      "s": "SPRINT · PROBLEM 22",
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
      "s": "Five points lie on one line, and four points lie",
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
      "s": "on a parallel line. How many triangles have all",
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
      "s": "three vertices among these nine points?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        320
       ],
       [
        810,
        320
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        520
       ],
       [
        810,
        520
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       210.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       450.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       690.0,
       320
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       270.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       390.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       510.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       630.0,
       520
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "poly",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ]
      ],
      "color": "rgba(52,168,83,.25)"
     },
     {
      "k": "curve",
      "pts": [
       [
        330.0,
        320
       ],
       [
        570.0,
        320
       ],
       [
        510.0,
        520
       ],
       [
        330.0,
        320
       ]
      ],
      "color": "#1a7f4b",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        190.0,
        290
       ],
       [
        470.0,
        290
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       330.0,
       260
      ],
      "s": "flat ✗",
      "size": 26,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        250.0,
        550
       ],
       [
        530.0,
        550
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       390.0,
       580
      ],
      "s": "flat ✗",
      "size": 26,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       640
      ],
      "s": "C(9, 3) = 84",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       690
      ],
      "s": "C(5, 3) = 10 · C(4, 3) = 4",
      "size": 30,
      "color": "#b3402e",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       740
      ],
      "s": "84 − 10 − 4 = 70",
      "size": 36,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "C(9, 3) = 9 × 8 × 7 ÷ 6 = 84"
    },
    {
     "at": "s2",
     "text": "All top: C(5, 3) = 10"
    },
    {
     "at": "s3",
     "text": "All bottom: C(4, 3) = 4"
    },
    {
     "at": "s4",
     "text": "84 − 10 − 4 = 70",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "2 top + 1 bottom: 40 · 1 top + 2 bottom: 30 → 70 ✓",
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
     "text": "✗ Count 3 points on one line → flat, not a triangle",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 9 × 8 × 7 without ÷ 6 → order doesn't matter",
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
      "s": "Six points lie on one line, and three points lie",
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
      "s": "on a parallel line. How many triangles?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        300
       ],
       [
        810,
        300
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        90,
        480
       ],
       [
        810,
        480
       ]
      ],
      "color": "#5f5a70",
      "w": 3,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       150.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       270.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       390.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       510.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       630.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       750.0,
       300
      ],
      "r": 14,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       330.0,
       480
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       450.0,
       480
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       570.0,
       480
      ],
      "r": 14,
      "fill": "#e05a4f",
      "text": null
     },
     {
      "k": "poly",
      "pts": [
       [
        270.0,
        300
       ],
       [
        510.0,
        300
       ],
       [
        570.0,
        480
       ]
      ],
      "color": "rgba(52,168,83,.25)"
     },
     {
      "k": "curve",
      "pts": [
       [
        270.0,
        300
       ],
       [
        510.0,
        300
       ],
       [
        570.0,
        480
       ],
       [
        270.0,
        300
       ]
      ],
      "color": "#1a7f4b",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        130.0,
        270
       ],
       [
        410.0,
        270
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       270.0,
       240
      ],
      "s": "flat ✗",
      "size": 26,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        310.0,
        510
       ],
       [
        590.0,
        510
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450.0,
       540
      ],
      "s": "flat ✗",
      "size": 26,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       620
      ],
      "s": "C(9, 3) = 84 · C(6, 3) = 20 · C(3, 3) = 1",
      "size": 28,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       690
      ],
      "s": "84 − 20 − 1 = 63",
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
     "text": "6 + 3 points: how many triangles?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "84 · C(6, 3) = 20 · C(3, 3) = 1"
    },
    {
     "at": "ans2",
     "text": "84 − 20 − 1 = 63",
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
     "text": "All triples − triples on one line = triangles",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
