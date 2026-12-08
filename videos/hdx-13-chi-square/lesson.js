window.LESSON = {
 "title": "Chi-Square on a Cross, Step by Step",
 "tag": "HEREDITY  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Heredity",
  "big": "GENE LAB",
  "sub": "Free interactive heredity tutorial · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 860,
    "h": 508,
    "parts": [
     {
      "k": "rect",
      "at": [
       10,
       20
      ],
      "w": 840,
      "h": 66,
      "text": null,
      "fill": "#ece4fb",
      "size": 30,
      "tc": null,
      "stroke": false
     },
     {
      "k": "label",
      "at": [
       165.0,
       54
      ],
      "s": "group",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       54
      ],
      "s": "O",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       54
      ],
      "s": "E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       54
      ],
      "s": "(O − E)² / E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       165.0,
       125
      ],
      "s": "round yellow",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       125
      ],
      "s": "96",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       125
      ],
      "s": "",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       125
      ],
      "s": "",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "id": "r0"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        161
       ],
       [
        850,
        161
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       197
      ],
      "s": "round green",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       197
      ],
      "s": "28",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       197
      ],
      "s": "",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       197
      ],
      "s": "",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "id": "r1"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        233
       ],
       [
        850,
        233
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       269
      ],
      "s": "wrinkled yellow",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       269
      ],
      "s": "30",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       269
      ],
      "s": "",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       269
      ],
      "s": "",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "id": "r2"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        305
       ],
       [
        850,
        305
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       341
      ],
      "s": "wrinkled green",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       341
      ],
      "s": "6",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       341
      ],
      "s": "",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       341
      ],
      "s": "",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "id": "r3"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        377
       ],
       [
        850,
        377
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "160 babies, not exactly 9:3:3:1. Chance, or a wrong hypothesis?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Observed: 96 · 28 · 30 · 6 → fit 9:3:3:1?",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "items": [
    {
     "at": "strat1",
     "text": "Expected counts → χ² = Σ (O − E)² / E → compare with the critical value",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "items": [
    {
     "at": "k1",
     "text": "Real counts are never perfect (100 flips ≠ exactly 50 heads)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "χ² = Σ (observed − expected)² / expected",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "Degrees of freedom = groups − 1 = 3",
     "kind": "bullet"
    },
    {
     "at": "k4",
     "text": "χ² < critical value (7.815 at p = 0.05) → could be chance",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Expected, then each term, then add",
   "diagram": {
    "w": 860,
    "h": 508,
    "parts": [
     {
      "k": "rect",
      "at": [
       10,
       20
      ],
      "w": 840,
      "h": 66,
      "text": null,
      "fill": "#ece4fb",
      "size": 30,
      "tc": null,
      "stroke": false
     },
     {
      "k": "label",
      "at": [
       165.0,
       54
      ],
      "s": "group",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       54
      ],
      "s": "O",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       54
      ],
      "s": "E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       54
      ],
      "s": "(O − E)² / E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       165.0,
       125
      ],
      "s": "round yellow",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       125
      ],
      "s": "96",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       125
      ],
      "s": "90",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       770,
       125
      ],
      "s": "36 / 90 = 0.40",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 1,
      "id": "r0"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        161
       ],
       [
        850,
        161
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       197
      ],
      "s": "round green",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       197
      ],
      "s": "28",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       197
      ],
      "s": "30",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       770,
       197
      ],
      "s": "4 / 30 ≈ 0.13",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 2,
      "id": "r1"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        233
       ],
       [
        850,
        233
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       269
      ],
      "s": "wrinkled yellow",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       269
      ],
      "s": "30",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       269
      ],
      "s": "30",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       770,
       269
      ],
      "s": "0 / 30 = 0",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 3,
      "id": "r2"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        305
       ],
       [
        850,
        305
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       341
      ],
      "s": "wrinkled green",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       341
      ],
      "s": "6",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       341
      ],
      "s": "10",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       770,
       341
      ],
      "s": "16 / 10 = 1.60",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 3,
      "id": "r3"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        377
       ],
       [
        850,
        377
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       770,
       427
      ],
      "s": "χ² ≈ 2.13",
      "size": 38,
      "color": "#1a7f4b",
      "align": "center",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Expected: 9/16, 3/16, 3/16, 1/16 of 160 → 90, 30, 30, 10",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "(96 − 90)² / 90 = 0.40",
     "hi": [
      "r0"
     ]
    },
    {
     "at": "s3",
     "text": "(28 − 30)² / 30 ≈ 0.13",
     "hi": [
      "r1"
     ]
    },
    {
     "at": "s4",
     "text": "0 + (6 − 10)² / 10 = 1.60",
     "hi": [
      "r2",
      "r3"
     ]
    },
    {
     "at": "s5",
     "text": "χ² ≈ 0.40 + 0.13 + 0 + 1.60 = 2.13",
     "kind": "eq"
    },
    {
     "at": "s6",
     "text": "2.13 < 7.815 → the data FIT 9:3:3:1",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Off by 4 matters more out of 10 than out of 90 → divide by expected",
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
     "text": "✗ Use percentages   ✓ use the actual counts",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Skip the square   ✓ square, or + and − cancel",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 860,
    "h": 364,
    "parts": [
     {
      "k": "rect",
      "at": [
       10,
       20
      ],
      "w": 840,
      "h": 66,
      "text": null,
      "fill": "#ece4fb",
      "size": 30,
      "tc": null,
      "stroke": false
     },
     {
      "k": "label",
      "at": [
       165.0,
       54
      ],
      "s": "group",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       54
      ],
      "s": "O",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       54
      ],
      "s": "E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       770,
       54
      ],
      "s": "(O − E)² / E",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       165.0,
       125
      ],
      "s": "tall",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       125
      ],
      "s": "84",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       125
      ],
      "s": "75",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       770,
       125
      ],
      "s": "81 / 75 = 1.08",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 1,
      "id": "r0"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        161
       ],
       [
        850,
        161
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       165.0,
       197
      ],
      "s": "short",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       197
      ],
      "s": "16",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       580,
       197
      ],
      "s": "25",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       770,
       197
      ],
      "s": "81 / 25 = 3.24",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 1,
      "id": "r1"
     },
     {
      "k": "wire",
      "pts": [
       [
        10,
        233
       ],
       [
        850,
        233
       ]
      ],
      "w": 2,
      "color": "#ddd6ea"
     },
     {
      "k": "label",
      "at": [
       770,
       283
      ],
      "s": "χ² = 4.32",
      "size": 38,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "84 tall, 16 short. Fit 3:1? Critical value (1 df) = 3.841",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Expected 75 and 25 → 1.08 + 3.24",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "χ² = 4.32 > 3.841 → REJECT 3:1",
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
     "text": "Expected → Σ (O − E)² / E → compare with the critical value (df = groups − 1)",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "from": "cta",
   "items": []
  }
 ]
};
