window.LESSON = {
 "title": "The Sliding Ladder: Pythagorean Triples",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 13",
 "cover": true,
 "badge": "TOOL: Pythagorean triples",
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
      "s": "SPRINT · PROBLEM 13",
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
      "s": "A 13-foot ladder leans on a wall, its foot 5 feet",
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
      "s": "from the wall. The foot slides out to 12 feet.",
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
      "s": "How many feet does the top slide down?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        700,
        700
       ],
       [
        700,
        228
       ]
      ],
      "color": "#2a2440",
      "w": 8,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        700
       ],
       [
        760,
        700
       ]
      ],
      "color": "#2a2440",
      "w": 6,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        520,
        700
       ],
       [
        700,
        268
       ]
      ],
      "color": "#6b3fc4",
      "w": 10,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       610.0,
       738
      ],
      "s": "5 ft",
      "size": 24,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       554.0,
       484.0
      ],
      "s": "13 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       716,
       268
      ],
      "s": "? ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       300,
       300
      ],
      "s": "top drops ? ft",
      "size": 40,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "The foot slips out: how far does the top drop?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "13 ft ladder · foot 5 ft → 12 ft",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: Pythagorean triples",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "A right triangle with a fixed hypotenuse",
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
      "s": "SPRINT · PROBLEM 13",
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
      "s": "A 13-foot ladder leans on a wall, its foot 5 feet",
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
      "s": "from the wall. The foot slides out to 12 feet.",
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
      "s": "How many feet does the top slide down?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        700,
        700
       ],
       [
        700,
        228
       ]
      ],
      "color": "#2a2440",
      "w": 8,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        700
       ],
       [
        760,
        700
       ]
      ],
      "color": "#2a2440",
      "w": 6,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        520,
        700
       ],
       [
        700,
        268
       ]
      ],
      "color": "#6b3fc4",
      "w": 10,
      "dash": null,
      "grow": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       610.0,
       738
      ],
      "s": "5 ft",
      "size": 24,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       554.0,
       484.0
      ],
      "s": "13 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       60,
       300
      ],
      "s": "a² + b² = c²",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       60,
       380
      ],
      "s": "c = ladder, fixed",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       60,
       470
      ],
      "s": "3-4-5",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       60,
       530
      ],
      "s": "5-12-13",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       60,
       590
      ],
      "s": "7-24-25",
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
     "text": "Wall + ground + ladder = right triangle",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "The ladder (hypotenuse) never changes",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Triples: 3-4-5 · 5-12-13 · 7-24-25",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Before and after",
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
      "s": "SPRINT · PROBLEM 13",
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
      "s": "A 13-foot ladder leans on a wall, its foot 5 feet",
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
      "s": "from the wall. The foot slides out to 12 feet.",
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
      "s": "How many feet does the top slide down?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        700,
        700
       ],
       [
        700,
        228
       ]
      ],
      "color": "#2a2440",
      "w": 8,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        700
       ],
       [
        760,
        700
       ]
      ],
      "color": "#2a2440",
      "w": 6,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        520,
        700
       ],
       [
        700,
        268
       ]
      ],
      "color": "#6b3fc4",
      "w": 10,
      "dash": null,
      "grow": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       610.0,
       738
      ],
      "s": "5 ft",
      "size": 24,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       554.0,
       484.0
      ],
      "s": "13 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       716,
       268
      ],
      "s": "12 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        268,
        700
       ],
       [
        700,
        520
       ]
      ],
      "color": "#f2b705",
      "w": 10,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       484.0,
       738
      ],
      "s": "12 ft",
      "size": 24,
      "color": "#f2b705",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       716,
       520
      ],
      "s": "5 ft",
      "size": 26,
      "color": "#f2b705",
      "align": "left",
      "show": 3
     },
     {
      "k": "arrow",
      "a": [
       820,
       268
      ],
      "b": [
       820,
       520
      ],
      "color": "#b3402e",
      "label": null,
      "show": 4
     },
     {
      "k": "label",
      "at": [
       860,
       394.0
      ],
      "s": "7",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       60,
       300
      ],
      "s": "5-12-13",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       60,
       370
      ],
      "s": "12-5-13",
      "size": 36,
      "color": "#f2b705",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       60,
       460
      ],
      "s": "12 − 5 = 7 ft",
      "size": 38,
      "color": "#1a7f4b",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Before: leg 5, hypotenuse 13"
    },
    {
     "at": "s2",
     "text": "5-12-13 → top at 12 ft"
    },
    {
     "at": "s3",
     "text": "After: foot at 12 ft · same triple"
    },
    {
     "at": "s4",
     "text": "Top at 5 ft"
    },
    {
     "at": "s5",
     "text": "12 − 5 = 7 ft",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Check: 25 + 144 = 169 = 13² ✓",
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
     "text": "✗ 13 − 5 → use a² + b² = c² for each position",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Change the ladder's length → it stays 13 ft",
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
      "s": "A 25-foot ladder's foot is 7 feet from the wall. It",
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
      "s": "slides out to 15 feet. How far does the top drop?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        700,
        700
       ],
       [
        700,
        204
       ]
      ],
      "color": "#2a2440",
      "w": 8,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        700
       ],
       [
        760,
        700
       ]
      ],
      "color": "#2a2440",
      "w": 6,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        567,
        700
       ],
       [
        700,
        244
       ]
      ],
      "color": "#6b3fc4",
      "w": 10,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       633.5,
       738
      ],
      "s": "7 ft",
      "size": 24,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       577.5,
       472.0
      ],
      "s": "25 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       716,
       244
      ],
      "s": "24 ft",
      "size": 26,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        415,
        700
       ],
       [
        700,
        320
       ]
      ],
      "color": "#f2b705",
      "w": 10,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       557.5,
       738
      ],
      "s": "15 ft",
      "size": 24,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       716,
       320
      ],
      "s": "20 ft",
      "size": 26,
      "color": "#f2b705",
      "align": "left",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       820,
       244
      ],
      "b": [
       820,
       320
      ],
      "color": "#b3402e",
      "label": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       860,
       282.0
      ],
      "s": "4",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       60,
       300
      ],
      "s": "7-24-25 → 24 ft",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       60,
       370
      ],
      "s": "15-20-25 → 20 ft",
      "size": 32,
      "color": "#f2b705",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       60,
       460
      ],
      "s": "drop: 4 ft",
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
     "text": "25 ft ladder · foot 7 ft → 15 ft: drop?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "7-24-25 → 24 ft · 15-20-25 → 20 ft"
    },
    {
     "at": "ans2",
     "text": "4 ft",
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
     "text": "Right triangle · ladder = hypotenuse · triples before and after",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
