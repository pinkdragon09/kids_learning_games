window.LESSON = {
 "title": "NAND and Multiplexers, Step by Step",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "items": [
    {
     "at": "hook",
     "text": "One kind of gate can build any circuit",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "NOT, AND, OR from only NANDs · then the multiplexer",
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
     "text": "NOT (1 NAND) → AND (2) → OR via De Morgan (3)",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "diagram": {
    "w": 860,
    "h": 470,
    "parts": [
     {
      "k": "gate",
      "at": [
       430,
       90
      ],
      "type": "NAND"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        68
       ],
       [
        380,
        68
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        112
       ],
       [
        380,
        112
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        495,
        90
       ],
       [
        600,
        90
       ]
      ]
     },
     {
      "k": "table",
      "at": [
       175,
       190
      ],
      "cw": 170,
      "ch": 54,
      "head": true,
      "size": 32,
      "rows": [
       [
        "A",
        "B",
        "NAND"
       ],
       [
        0,
        0,
        1
       ],
       [
        0,
        1,
        1
       ],
       [
        1,
        0,
        1
       ],
       [
        1,
        1,
        0
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "NAND = NOT AND: 0 only when both inputs are 1",
     "kind": "bullet",
     "hi": [
      "row4"
     ]
    },
    {
     "at": "k2",
     "text": "Universal: builds every gate · NAND and NOR both are",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Only NANDs",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "gate",
      "at": [
       240,
       60
      ],
      "type": "NAND",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        305,
        60
       ],
       [
        360,
        60
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        60
       ],
       [
        160,
        60
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        38
       ],
       [
        160,
        82
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        38
       ],
       [
        190,
        38
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        82
       ],
       [
        190,
        82
       ]
      ],
      "show": 0
     },
     {
      "k": "label",
      "at": [
       112,
       70
      ],
      "s": "A",
      "size": 30,
      "color": "#6b3fc4",
      "align": "right",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       370,
       70
      ],
      "s": "NOT A",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 0
     },
     {
      "k": "gate",
      "at": [
       240,
       180
      ],
      "type": "NAND",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        130,
        158
       ],
       [
        190,
        158
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        130,
        202
       ],
       [
        190,
        202
       ]
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       120,
       168
      ],
      "s": "A",
      "size": 30,
      "color": "#6b3fc4",
      "align": "right",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       120,
       212
      ],
      "s": "B",
      "size": 30,
      "color": "#6b3fc4",
      "align": "right",
      "show": 1
     },
     {
      "k": "gate",
      "at": [
       500,
       180
      ],
      "type": "NAND",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        565,
        180
       ],
       [
        620,
        180
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        380,
        180
       ],
       [
        420,
        180
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        158
       ],
       [
        420,
        202
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        158
       ],
       [
        450,
        158
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        202
       ],
       [
        450,
        202
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        305,
        180
       ],
       [
        380,
        180
       ]
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       630,
       190
      ],
      "s": "A AND B",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       285
      ],
      "s": "A OR B = NOT( NOT A AND NOT B )",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "gate",
      "at": [
       240,
       360
      ],
      "type": "NAND",
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        305,
        360
       ],
       [
        360,
        360
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        360
       ],
       [
        160,
        360
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        338
       ],
       [
        160,
        382
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        338
       ],
       [
        190,
        338
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        382
       ],
       [
        190,
        382
       ]
      ],
      "show": 3
     },
     {
      "k": "label",
      "at": [
       112,
       370
      ],
      "s": "A",
      "size": 30,
      "color": "#6b3fc4",
      "align": "right",
      "show": 3
     },
     {
      "k": "gate",
      "at": [
       240,
       480
      ],
      "type": "NAND",
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        305,
        480
       ],
       [
        360,
        480
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        480
       ],
       [
        160,
        480
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        458
       ],
       [
        160,
        502
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        458
       ],
       [
        190,
        458
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        502
       ],
       [
        190,
        502
       ]
      ],
      "show": 3
     },
     {
      "k": "label",
      "at": [
       112,
       490
      ],
      "s": "B",
      "size": 30,
      "color": "#6b3fc4",
      "align": "right",
      "show": 3
     },
     {
      "k": "gate",
      "at": [
       560,
       420
      ],
      "type": "NAND",
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        360,
        360
       ],
       [
        450,
        360
       ],
       [
        450,
        398
       ],
       [
        510,
        398
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        360,
        480
       ],
       [
        450,
        480
       ],
       [
        450,
        442
       ],
       [
        510,
        442
       ]
      ],
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        625,
        420
       ],
       [
        690,
        420
       ]
      ],
      "show": 3
     },
     {
      "k": "label",
      "at": [
       700,
       430
      ],
      "s": "A OR B",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "NOT = NAND with tied inputs (1 gate)",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "AND = NAND → NOT (2 gates)",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "De Morgan: A OR B = NOT(NOT A AND NOT B)",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "OR = invert A, invert B → NAND (3 gates)",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The 2-to-1 multiplexer",
   "diagram": {
    "w": 860,
    "h": 570,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        140
       ],
       [
        420,
        140
       ],
       [
        560,
        280
       ],
       [
        800,
        280
       ]
      ],
      "w": 16,
      "color": "#bfe5c9",
      "show": 0,
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        420
       ],
       [
        420,
        420
       ],
       [
        560,
        280
       ],
       [
        800,
        280
       ]
      ],
      "w": 16,
      "color": "#bfe5c9",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        140
       ],
       [
        420,
        140
       ],
       [
        560,
        280
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        420
       ],
       [
        420,
        420
       ],
       [
        560,
        280
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        280
       ],
       [
        800,
        280
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       50,
       150
      ],
      "s": "A",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       50,
       430
      ],
      "s": "B",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       812,
       290
      ],
      "s": "Y",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       560,
       280
      ],
      "r": 26,
      "fill": "#ffffff",
      "text": null
     },
     {
      "k": "arrow",
      "a": [
       560,
       500
      ],
      "b": [
       560,
       312
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "label",
      "at": [
       560,
       540
      ],
      "s": "select S",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       250,
       90
      ],
      "s": "S = 0 → Y = A",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0,
      "hide": 1
     },
     {
      "k": "label",
      "at": [
       250,
       480
      ],
      "s": "S = 1 → Y = B",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "A railroad switch: S picks the track",
     "kind": "bullet"
    },
    {
     "at": "s5",
     "text": "S = 0 → Y = A · S = 1 → Y = B · Y = (NOT S · A) + (S · B)",
     "kind": "answer"
    }
   ],
   "from": "k3"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Any logic = AND, OR, NOT · NAND makes all three",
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
     "text": "✗ OR = 2 NANDs   ✓ invert both inputs first: 3 NANDs",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ S = 0 picks B   ✓ S = 0 picks A",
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
    "h": 570,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        420
       ],
       [
        420,
        420
       ],
       [
        560,
        280
       ],
       [
        800,
        280
       ]
      ],
      "w": 16,
      "color": "#bfe5c9",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        140
       ],
       [
        420,
        140
       ],
       [
        560,
        280
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        420
       ],
       [
        420,
        420
       ],
       [
        560,
        280
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        280
       ],
       [
        800,
        280
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       50,
       150
      ],
      "s": "A",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       50,
       430
      ],
      "s": "B",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       812,
       290
      ],
      "s": "Y",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       560,
       280
      ],
      "r": 26,
      "fill": "#ffffff",
      "text": null
     },
     {
      "k": "arrow",
      "a": [
       560,
       500
      ],
      "b": [
       560,
       312
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "label",
      "at": [
       560,
       540
      ],
      "s": "select S",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       150,
       110
      ],
      "s": "0",
      "size": 34,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       150,
       390
      ],
      "s": "1",
      "size": 34,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       600,
       430
      ],
      "s": "S = 1",
      "size": 34,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       700,
       230
      ],
      "s": "Y = B = 1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       40,
       245
      ],
      "w": 300,
      "h": 70,
      "text": "OR = 3 NANDs",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "How many NANDs make OR? · MUX with S = 1, A = 0, B = 1 → Y?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "3 NANDs",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "S = 1 passes B → Y = 1",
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
     "text": "NAND is universal: NOT 1 · AND 2 · OR 3 · MUX: select picks the input",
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
