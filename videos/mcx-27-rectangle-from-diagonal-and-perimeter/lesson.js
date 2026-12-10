window.LESSON = {
 "title": "Rectangle from Diagonal and Perimeter",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 27",
 "cover": true,
 "badge": "TOOL: Square the sum",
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
      "s": "SPRINT · PROBLEM 27",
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
      "s": "A rectangle has a diagonal of length 25 and a",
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
      "s": "perimeter of 62. What is its area?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       110,
       260
      ],
      "w": 420,
      "h": 150,
      "text": null,
      "fill": "rgba(74,127,224,.12)",
      "size": 30,
      "tc": null,
      "stroke": "#4a7fe0"
     },
     {
      "k": "curve",
      "pts": [
       [
        110,
        410
       ],
       [
        530,
        260
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       320.0,
       440
      ],
      "s": "a",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       84,
       335.0
      ],
      "s": "b",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       340.0,
       305.0
      ],
      "s": "25",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       520
      ],
      "s": "perimeter 62",
      "size": 34,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       640
      ],
      "s": "area = ?",
      "size": 56,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Diagonal 25, perimeter 62: area?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "No need for the sides",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: square the sum",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "(a + b)² = a² + b² + 2ab",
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
      "s": "SPRINT · PROBLEM 27",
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
      "s": "A rectangle has a diagonal of length 25 and a",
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
      "s": "perimeter of 62. What is its area?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       110,
       260
      ],
      "w": 420,
      "h": 150,
      "text": null,
      "fill": "rgba(74,127,224,.12)",
      "size": 30,
      "tc": null,
      "stroke": "#4a7fe0"
     },
     {
      "k": "curve",
      "pts": [
       [
        110,
        410
       ],
       [
        530,
        260
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       320.0,
       440
      ],
      "s": "a",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       84,
       335.0
      ],
      "s": "b",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       340.0,
       305.0
      ],
      "s": "25",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       500
      ],
      "s": "a + b = 31",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       570
      ],
      "s": "a² + b² = 625",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       650
      ],
      "s": "(a + b)² = a² + b² + 2ab",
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
     "text": "Half the perimeter: a + b = 31",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Diagonal: a² + b² = 625",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "(a + b)² = a² + b² + 2ab",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Square the sum",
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
      "s": "SPRINT · PROBLEM 27",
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
      "s": "A rectangle has a diagonal of length 25 and a",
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
      "s": "perimeter of 62. What is its area?",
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
      "s": "31² = 961",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       350
      ],
      "s": "961 = 625 + 2ab",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       440
      ],
      "s": "2ab = 336",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       540
      ],
      "s": "ab = 168",
      "size": 48,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       640
      ],
      "s": "(7 × 24 = 168 · 7² + 24² = 625)",
      "size": 28,
      "color": "#5f5a70",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "31² = 961"
    },
    {
     "at": "s2",
     "text": "961 = 625 + 2ab"
    },
    {
     "at": "s3",
     "text": "2ab = 336"
    },
    {
     "at": "s4",
     "text": "Area ab = 168",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Sides 7 and 24 → 7 × 24 = 168 ✓",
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
     "text": "✗ a + b = 62 → the perimeter counts each side twice",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Solve for the sides first → slower, not needed",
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
      "s": "A rectangle has a diagonal of length 10 and a",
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
      "s": "perimeter of 28. What is its area?",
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
      "s": "a + b = 14 · a² + b² = 100",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       360
      ],
      "s": "196 = 100 + 2ab → 2ab = 96",
      "size": 34,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       460
      ],
      "s": "area = 48",
      "size": 48,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Diagonal 10, perimeter 28: area?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "14² = 196 → 196 − 100 = 96"
    },
    {
     "at": "ans2",
     "text": "2ab = 96 → 48",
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
     "text": "a + b and a² + b² · square the sum · leftover = 2 × area",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
