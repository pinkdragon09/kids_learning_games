window.LESSON = {
 "title": "Remainder of 2¹⁰⁰ ÷ 7: Find the Cycle",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 18",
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
      "s": "SPRINT · PROBLEM 18",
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
      "s": "What is the remainder when 2¹⁰⁰",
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
      "s": "is divided by 7?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       300
      ],
      "s": "2¹⁰⁰ = 1,267,650,600,…",
      "size": 40,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       380
      ],
      "s": "(31 digits)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       540
      ],
      "s": "÷ 7 → remainder ?",
      "size": 56,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "2¹⁰⁰ has 31 digits: remainder ÷ 7?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Remainders repeat",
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
   "head": "Remainders cycle",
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
      "s": "SPRINT · PROBLEM 18",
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
      "s": "What is the remainder when 2¹⁰⁰",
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
      "s": "is divided by 7?",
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
      "s": "double, then take the remainder",
      "size": 32,
      "color": "#5f5a70",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       160,
       330
      ],
      "s": "2¹",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       160,
       400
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
      "k": "label",
      "at": [
       280,
       330
      ],
      "s": "2²",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       280,
       400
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
      "k": "label",
      "at": [
       400,
       330
      ],
      "s": "2³",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       400,
       400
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
       490,
       400
      ],
      "s": "↺",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       560
      ],
      "s": "8 = 7 + 1 → back to 1",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       640
      ],
      "s": "cycle length 3",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Next remainder: double, then reduce",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "2, 4, 8 → 1: remainders 2, 4, 1",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Cycle length 3",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Use the exponent's remainder",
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
      "s": "SPRINT · PROBLEM 18",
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
      "s": "What is the remainder when 2¹⁰⁰",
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
      "s": "is divided by 7?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       160,
       260
      ],
      "s": "2¹",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       160,
       330
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "circle",
      "at": [
       160,
       330
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "2",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       280,
       260
      ],
      "s": "2²",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       280,
       330
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36
     },
     {
      "k": "label",
      "at": [
       400,
       260
      ],
      "s": "2³",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       400,
       330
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
       160,
       330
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
       490,
       330
      ],
      "s": "↺",
      "size": 44,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       490
      ],
      "s": "100 = 3 × 33 + 1 → 1st spot",
      "size": 36,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       580
      ],
      "s": "remainder: 2",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "100 ÷ 3 = 33 R 1"
    },
    {
     "at": "s2",
     "text": "→ 1st spot of the cycle"
    },
    {
     "at": "s3",
     "text": "2¹⁰⁰ ÷ 7 leaves 2",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "2³ = 8 = 7 + 1 → every 3 steps back to 1",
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
     "text": "✗ Answer 1 (the exponent's remainder) → it picks the spot: 2",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Start at 2⁰ → start at 2¹",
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
      "s": "What is the remainder when 3¹⁰⁰",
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
      "s": "is divided by 7?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       110,
       260
      ],
      "s": "3¹",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       110,
       330
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       225,
       260
      ],
      "s": "3²",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       225,
       330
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
      "k": "label",
      "at": [
       340,
       260
      ],
      "s": "3³",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       340,
       330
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
      "k": "label",
      "at": [
       455,
       260
      ],
      "s": "3⁴",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       455,
       330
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
       455,
       330
      ],
      "r": 40,
      "fill": "#fff4cc",
      "text": "4",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       570,
       260
      ],
      "s": "3⁵",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       570,
       330
      ],
      "r": 40,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#6b3fc4",
      "lw": 4,
      "size": 36,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       685,
       260
      ],
      "s": "3⁶",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       685,
       330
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
      "k": "circle",
      "at": [
       455,
       330
      ],
      "r": 50,
      "fill": null,
      "text": null,
      "stroke": "#1a7f4b",
      "lw": 7,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       770,
       330
      ],
      "s": "↺",
      "size": 44,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       490
      ],
      "s": "100 = 6 × 16 + 4 → 4th spot",
      "size": 36,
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
      "s": "remainder: 4",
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
     "text": "Remainder of 3¹⁰⁰ ÷ 7?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "3, 2, 6, 4, 5, 1 · cycle length 6"
    },
    {
     "at": "ans2",
     "text": "100 = 6 × 16 + 4 → 4",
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
     "text": "List remainders until they repeat · exponent ÷ cycle length · remainder picks the spot",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
