window.LESSON = {
 "title": "Capacitors in Series and Parallel, Step by Step",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        20,
        290
       ],
       [
        70,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        290
       ],
       [
        840,
        290
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       20,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       840,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        150
       ],
       [
        190,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       190,
       150
      ],
      "b": [
       310,
       150
      ],
      "label": "6 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        310,
        150
       ],
       [
        490,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       490,
       150
      ],
      "b": [
       610,
       150
      ],
      "label": "3 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
        150
       ],
       [
        790,
        150
       ],
       [
        790,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        430
       ],
       [
        370,
        430
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       370,
       430
      ],
      "b": [
       490,
       430
      ],
      "label": "4 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        490,
        430
       ],
       [
        790,
        430
       ],
       [
        790,
        290
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Capacitors: the reverse of resistors",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "6 μF and 3 μF in series, in parallel with 4 μF → total?",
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
     "text": "Inside out: series pair first → then the parallel branch",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "label",
      "at": [
       215,
       40
      ],
      "s": "parallel: ADD",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        120
       ],
       [
        80,
        400
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        350,
        120
       ],
       [
        350,
        400
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       80,
       170
      ],
      "b": [
       350,
       170
      ],
      "label": "C₁"
     },
     {
      "k": "C",
      "a": [
       80,
       330
      ],
      "b": [
       350,
       330
      ],
      "label": "C₂"
     },
     {
      "k": "label",
      "at": [
       215,
       470
      ],
      "s": "C = C₁ + C₂",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       645,
       40
      ],
      "s": "series: product ÷ sum",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "C",
      "a": [
       480,
       250
      ],
      "b": [
       640,
       250
      ],
      "label": "C₁",
      "show": 1
     },
     {
      "k": "C",
      "a": [
       640,
       250
      ],
      "b": [
       800,
       250
      ],
      "label": "C₂",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       645,
       470
      ],
      "s": "C = C₁C₂ ÷ (C₁ + C₂)",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Parallel: C = C₁ + C₂ (bigger plates)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Series: C = C₁C₂ ÷ (C₁ + C₂)",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "Series total < the smallest capacitor",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Inside out",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        20,
        290
       ],
       [
        70,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        290
       ],
       [
        840,
        290
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       20,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       840,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        150
       ],
       [
        190,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       190,
       150
      ],
      "b": [
       310,
       150
      ],
      "label": "6 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        310,
        150
       ],
       [
        490,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       490,
       150
      ],
      "b": [
       610,
       150
      ],
      "label": "3 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
        150
       ],
       [
        790,
        150
       ],
       [
        790,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        430
       ],
       [
        370,
        430
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       370,
       430
      ],
      "b": [
       490,
       430
      ],
      "label": "4 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        490,
        430
       ],
       [
        790,
        430
       ],
       [
        790,
        290
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       150,
       70
      ],
      "w": 500,
      "h": 130,
      "text": null,
      "fill": "rgba(0,0,0,0)",
      "size": 30,
      "tc": null,
      "stroke": "#1a7f4b",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       400,
       240
      ],
      "s": "pair = 2 μF",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       540
      ],
      "s": "total = 2 + 4 = 6 μF",
      "size": 38,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Series: 6 × 3 ÷ (6 + 3) = 18 ÷ 9 = 2 μF",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "Check: 2 < 3 ✓",
     "kind": "good"
    },
    {
     "at": "s3",
     "text": "Parallel: 2 + 4 = 6 μF",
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
     "text": "Parallel = bigger plates → adds · series = plates farther apart → smaller",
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
     "text": "✗ Resistor rules   ✓ capacitors: parallel adds, series is product ÷ sum",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Skip the check   ✓ series < smallest · parallel > largest",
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
    "h": 580,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        20,
        290
       ],
       [
        70,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        290
       ],
       [
        840,
        290
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       20,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       840,
       290
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        150
       ],
       [
        190,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       190,
       150
      ],
      "b": [
       310,
       150
      ],
      "label": "4 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        310,
        150
       ],
       [
        490,
        150
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       490,
       150
      ],
      "b": [
       610,
       150
      ],
      "label": "12 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
        150
       ],
       [
        790,
        150
       ],
       [
        790,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        290
       ],
       [
        70,
        430
       ],
       [
        370,
        430
       ]
      ]
     },
     {
      "k": "C",
      "a": [
       370,
       430
      ],
      "b": [
       490,
       430
      ],
      "label": "5 μF"
     },
     {
      "k": "wire",
      "pts": [
       [
        490,
        430
       ],
       [
        790,
        430
       ],
       [
        790,
        290
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       150,
       70
      ],
      "w": 500,
      "h": 130,
      "text": null,
      "fill": "rgba(0,0,0,0)",
      "size": 30,
      "tc": null,
      "stroke": "#1a7f4b",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       400,
       240
      ],
      "s": "pair = 3 μF",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       540
      ],
      "s": "total = 3 + 5 = 8 μF",
      "size": 38,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "4 μF and 12 μF in series, in parallel with 5 μF → total?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Series: 4 × 12 ÷ 16 = 3 μF",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "Parallel: 3 + 5 = 8 μF",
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
     "text": "Parallel adds · series: product ÷ sum (smaller than the smallest) · inside out",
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
