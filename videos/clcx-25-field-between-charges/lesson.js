window.LESSON = {
 "title": "Electric Fields as Arrows: Two Charges, Then Flip One",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 25  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 25",
   "diagram": {
    "w": 900,
    "h": 340,
    "parts": [
     {
      "k": "arrow",
      "a": [
       30,
       200
      ],
      "b": [
       880,
       200
      ],
      "color": "#9a94ab"
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        190
       ],
       [
        100,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       100,
       128
      ],
      "s": "−3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        190
       ],
       [
        400,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       400,
       128
      ],
      "s": "0",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        190
       ],
       [
        500,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       500,
       128
      ],
      "s": "1",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        190
       ],
       [
        700,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       700,
       128
      ],
      "s": "+3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "q",
      "at": [
       100,
       200
      ],
      "sign": "+",
      "label": "+3 C",
      "id": "qL"
     },
     {
      "k": "q",
      "at": [
       700,
       200
      ],
      "sign": "+",
      "label": "+3 C",
      "id": "qR"
     },
     {
      "k": "dot",
      "at": [
       500,
       200
      ],
      "r": 12,
      "color": "#6b3fc4"
     },
     {
      "k": "arrow",
      "a": [
       500,
       95
      ],
      "b": [
       560,
       95
      ],
      "color": "#b3402e",
      "w": 8,
      "label": "3k/16",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       500,
       30
      ],
      "b": [
       260,
       30
      ],
      "color": "#3b6fd8",
      "w": 8,
      "label": "12k/16",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       500,
       280
      ],
      "b": [
       320,
       280
      ],
      "color": "#1a7f4b",
      "w": 10,
      "label": "net 9k/16",
      "ly": 36,
      "show": 2
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "hook",
     "text": "Field at x = 1 m: draw arrows, add them",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "items": [
    {
     "at": "idea1",
     "text": "E = kq / r²: away from +, toward −",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "Many charges: add the arrows (superposition)",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "diagram": {
    "w": 900,
    "h": 340,
    "parts": [
     {
      "k": "arrow",
      "a": [
       30,
       200
      ],
      "b": [
       880,
       200
      ],
      "color": "#9a94ab"
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        190
       ],
       [
        100,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       100,
       128
      ],
      "s": "−3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        190
       ],
       [
        400,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       400,
       128
      ],
      "s": "0",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        190
       ],
       [
        500,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       500,
       128
      ],
      "s": "1",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        190
       ],
       [
        700,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       700,
       128
      ],
      "s": "+3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "q",
      "at": [
       100,
       200
      ],
      "sign": "+",
      "label": "+3 C",
      "id": "qL"
     },
     {
      "k": "q",
      "at": [
       700,
       200
      ],
      "sign": "+",
      "label": "+3 C",
      "id": "qR"
     },
     {
      "k": "dot",
      "at": [
       500,
       200
      ],
      "r": 12,
      "color": "#6b3fc4"
     },
     {
      "k": "arrow",
      "a": [
       500,
       95
      ],
      "b": [
       560,
       95
      ],
      "color": "#b3402e",
      "w": 8,
      "label": "3k/16",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       500,
       30
      ],
      "b": [
       260,
       30
      ],
      "color": "#3b6fd8",
      "w": 8,
      "label": "12k/16",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       500,
       280
      ],
      "b": [
       320,
       280
      ],
      "color": "#1a7f4b",
      "w": 10,
      "label": "net 9k/16",
      "ly": 36,
      "show": 2
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "plan",
     "text": "Plan: distance → size and direction → add",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "Left: r = 4 m → 3k/16, to the right",
     "hi": [
      "qL"
     ]
    },
    {
     "at": "s2",
     "text": "Right: r = 2 m → 12k/16, to the left",
     "hi": [
      "qR"
     ]
    },
    {
     "at": "s3",
     "text": "Net: 12k/16 − 3k/16 = 9k/16, left (≈ 5.1 × 10⁹ N/C)",
     "kind": "answer"
    }
   ],
   "from": "q"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Flip the left charge",
   "diagram": {
    "w": 900,
    "h": 340,
    "parts": [
     {
      "k": "arrow",
      "a": [
       30,
       200
      ],
      "b": [
       880,
       200
      ],
      "color": "#9a94ab"
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        190
       ],
       [
        100,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       100,
       128
      ],
      "s": "−3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        190
       ],
       [
        400,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       400,
       128
      ],
      "s": "0",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        190
       ],
       [
        500,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       500,
       128
      ],
      "s": "1",
      "size": 26,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        190
       ],
       [
        700,
        210
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       700,
       128
      ],
      "s": "+3",
      "size": 26,
      "align": "center"
     },
     {
      "k": "q",
      "at": [
       100,
       200
      ],
      "sign": "-",
      "label": "−3 C",
      "id": "qL"
     },
     {
      "k": "q",
      "at": [
       700,
       200
      ],
      "sign": "+",
      "label": "+3 C",
      "id": "qR"
     },
     {
      "k": "dot",
      "at": [
       500,
       200
      ],
      "r": 12,
      "color": "#6b3fc4"
     },
     {
      "k": "arrow",
      "a": [
       500,
       95
      ],
      "b": [
       440,
       95
      ],
      "color": "#b3402e",
      "w": 8,
      "label": "3k/16",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       500,
       30
      ],
      "b": [
       260,
       30
      ],
      "color": "#3b6fd8",
      "w": 8,
      "label": "12k/16"
     },
     {
      "k": "arrow",
      "a": [
       500,
       280
      ],
      "b": [
       200,
       280
      ],
      "color": "#1a7f4b",
      "w": 10,
      "label": "net 15k/16",
      "ly": 36,
      "show": 1
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "f1",
     "text": "−3 C: field points TOWARD it → 3k/16, left",
     "hi": [
      "qL"
     ]
    },
    {
     "at": "f2",
     "text": "Net: 3k/16 + 12k/16 = 15k/16, left (≈ 8.4 × 10⁹ N/C)",
     "kind": "answer"
    }
   ],
   "from": "f1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "Flip a charge → flip its arrow: fighting → teaming up",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "Two equal + charges: E = 0 exactly at the midpoint",
     "kind": "good"
    }
   ],
   "from": "why1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Adding sizes without directions",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Forgetting r²: twice as far → ¼ the field",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "+4 C at x = −2 m, +1 C at x = +2 m. E at the origin? Where is E = 0?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "E(0) = k − k/4 = 0.75k, to the right"
    },
    {
     "at": "ans2",
     "text": "E = 0 at x = 2/3 m (closer to the smaller charge)",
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
     "text": "Each charge → an arrow kq/r² · away from +, toward − · add the arrows",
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
