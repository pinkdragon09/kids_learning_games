window.LESSON = {
 "title": "Two NOR Gates That Remember: The SR Latch",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 11  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 11",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "gate",
      "at": [
       360,
       90
      ],
      "type": "NOR",
      "id": "g1"
     },
     {
      "k": "gate",
      "at": [
       360,
       270
      ],
      "type": "NOR",
      "id": "g2"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        70
       ],
       [
        310,
        70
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
        310,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        90
       ],
       [
        600,
        90
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        270
       ],
       [
        600,
        270
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        90
       ],
       [
        500,
        145
       ],
       [
        250,
        215
       ],
       [
        250,
        250
       ],
       [
        310,
        250
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        270
       ],
       [
        500,
        215
       ],
       [
        250,
        145
       ],
       [
        250,
        110
       ],
       [
        310,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       56,
       70
      ],
      "s": "TOP",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       56,
       290
      ],
      "s": "BOTTOM",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       640,
       90
      ],
      "s": "Q",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       640,
       270
      ],
      "s": "Q̄",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       20
      ],
      "s": "feedback",
      "size": 26,
      "align": "center",
      "color": "#e0762a"
     },
     {
      "k": "dot",
      "at": [
       500,
       90
      ]
     },
     {
      "k": "dot",
      "at": [
       500,
       270
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Two NOR gates → a 1-bit memory",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "head": "The NOR gate",
   "diagram": {
    "w": 520,
    "h": 330,
    "parts": [
     {
      "k": "table",
      "at": [
       20,
       10
      ],
      "cw": 160,
      "ch": 62,
      "head": true,
      "size": 36,
      "rows": [
       [
        "A",
        "B",
        "NOR"
       ],
       [
        0,
        0,
        1
       ],
       [
        0,
        1,
        0
       ],
       [
        1,
        0,
        0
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
     "at": "idea1",
     "text": "NOR = NOT OR: output 1 only when both inputs are 0",
     "hi": [
      "row1"
     ]
    },
    {
     "at": "idea2",
     "text": "Any input 1 → output forced to 0",
     "kind": "good",
     "hi": [
      "row2",
      "row3",
      "row4"
     ]
    },
    {
     "at": "idea3",
     "text": "Both inputs 0 → output depends on the other wire",
     "kind": "bullet",
     "hi": [
      "row1"
     ]
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The latch",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "gate",
      "at": [
       360,
       90
      ],
      "type": "NOR",
      "id": "g1"
     },
     {
      "k": "gate",
      "at": [
       360,
       270
      ],
      "type": "NOR",
      "id": "g2"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        70
       ],
       [
        310,
        70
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
        310,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        90
       ],
       [
        600,
        90
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        270
       ],
       [
        600,
        270
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        90
       ],
       [
        500,
        145
       ],
       [
        250,
        215
       ],
       [
        250,
        250
       ],
       [
        310,
        250
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        270
       ],
       [
        500,
        215
       ],
       [
        250,
        145
       ],
       [
        250,
        110
       ],
       [
        310,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       56,
       70
      ],
      "s": "TOP",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       56,
       290
      ],
      "s": "BOTTOM",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       640,
       90
      ],
      "s": "Q",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       640,
       270
      ],
      "s": "Q̄",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       20
      ],
      "s": "feedback",
      "size": 26,
      "align": "center",
      "color": "#e0762a"
     },
     {
      "k": "dot",
      "at": [
       500,
       90
      ]
     },
     {
      "k": "dot",
      "at": [
       500,
       270
      ]
     }
    ]
   },
   "items": [
    {
     "at": "q",
     "text": "Start: TOP = 0, BOTTOM = 0, Q = 1",
     "kind": "note"
    },
    {
     "at": "plan",
     "text": "Plan: find the gate forced by a 1, then follow the feedback",
     "kind": "good"
    }
   ],
   "from": "q"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step by step",
   "diagram": {
    "w": 760,
    "h": 470,
    "parts": [
     {
      "k": "table",
      "at": [
       20,
       10
      ],
      "cw": 180,
      "ch": 64,
      "head": true,
      "size": 34,
      "rows": [
       [
        "step",
        "TOP",
        "BOTTOM",
        "Q"
       ],
       [
        "start",
        0,
        0,
        1
       ],
       [
        "1",
        0,
        1,
        1
       ],
       [
        "2",
        0,
        0,
        1
       ],
       [
        "3",
        1,
        0,
        0
       ],
       [
        "4",
        0,
        0,
        0
       ],
       [
        "5",
        0,
        1,
        1
       ],
       [
        "6",
        0,
        0,
        1
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "BOTTOM = 1 → Q̄ = 0 → Q = 1",
     "hi": [
      "row2"
     ]
    },
    {
     "at": "s2",
     "text": "BOTTOM = 0 → hold: Q = 1",
     "hi": [
      "row3"
     ]
    },
    {
     "at": "s3",
     "text": "TOP = 1 → Q = 0, Q̄ = 1",
     "hi": [
      "row4"
     ]
    },
    {
     "at": "s4",
     "text": "TOP = 0 → hold: Q = 0",
     "hi": [
      "row5"
     ]
    },
    {
     "at": "s5",
     "text": "BOTTOM = 1 → Q = 1",
     "hi": [
      "row6"
     ]
    },
    {
     "at": "s6",
     "text": "BOTTOM = 0 → hold: Q = 1",
     "hi": [
      "row7"
     ]
    },
    {
     "at": "res",
     "text": "Q: 1, 1, 0, 0, 1, 1",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "diagram": {
    "w": 760,
    "h": 470,
    "parts": [
     {
      "k": "table",
      "at": [
       20,
       10
      ],
      "cw": 180,
      "ch": 64,
      "head": true,
      "size": 34,
      "rows": [
       [
        "step",
        "TOP",
        "BOTTOM",
        "Q"
       ],
       [
        "start",
        0,
        0,
        1
       ],
       [
        "1",
        0,
        1,
        1
       ],
       [
        "2",
        0,
        0,
        1
       ],
       [
        "3",
        1,
        0,
        0
       ],
       [
        "4",
        0,
        0,
        0
       ],
       [
        "5",
        0,
        1,
        1
       ],
       [
        "6",
        0,
        0,
        1
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "why1",
     "text": "Steps 2 and 4: same inputs (0, 0), different Q → memory!",
     "kind": "good",
     "hi": [
      "row3",
      "row5"
     ]
    },
    {
     "at": "why2",
     "text": "BOTTOM = SET (Q → 1),  TOP = RESET (Q → 0)",
     "kind": "bullet"
    }
   ],
   "from": "why1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Reading only the current inputs: you need the previous state",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Both inputs 1: Q = Q̄ = 0, not opposites (forbidden)",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "gate",
      "at": [
       360,
       90
      ],
      "type": "NOR",
      "id": "g1"
     },
     {
      "k": "gate",
      "at": [
       360,
       270
      ],
      "type": "NOR",
      "id": "g2"
     },
     {
      "k": "wire",
      "pts": [
       [
        70,
        70
       ],
       [
        310,
        70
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
        310,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        90
       ],
       [
        600,
        90
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        270
       ],
       [
        600,
        270
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        90
       ],
       [
        500,
        145
       ],
       [
        250,
        215
       ],
       [
        250,
        250
       ],
       [
        310,
        250
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        270
       ],
       [
        500,
        215
       ],
       [
        250,
        145
       ],
       [
        250,
        110
       ],
       [
        310,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       56,
       70
      ],
      "s": "TOP",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       56,
       290
      ],
      "s": "BOTTOM",
      "size": 28,
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       640,
       90
      ],
      "s": "Q",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       640,
       270
      ],
      "s": "Q̄",
      "size": 38,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       20
      ],
      "s": "feedback",
      "size": 26,
      "align": "center",
      "color": "#e0762a"
     },
     {
      "k": "dot",
      "at": [
       500,
       90
      ]
     },
     {
      "k": "dot",
      "at": [
       500,
       270
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Start Q = 0. TOP→1, TOP→0, BOTTOM→1, BOTTOM→0, TOP→1",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "TOP = 1 → Q = 0; TOP = 0 → hold 0"
    },
    {
     "at": "ans2",
     "text": "BOTTOM = 1 → Q = 1; hold 1; TOP = 1 → Q = 0"
    },
    {
     "at": "ans3",
     "text": "Q: 0, 0, 1, 1, 0",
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
     "text": "A 1 into a NOR forces 0 · (0, 0) holds · cross-coupled NORs = 1-bit memory",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "items": [],
   "from": "cta"
  }
 ]
};
