window.LESSON = {
 "title": "Half and Full Adders, Step by Step",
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
     "text": "Computers add with circuits called adders",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Add two bits with gates · then 11 + 01 in binary",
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
     "text": "Truth table → a gate for each output → pass the carry left",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Adding two bits",
   "diagram": {
    "w": 860,
    "h": 460,
    "parts": [
     {
      "k": "table",
      "at": [
       130,
       30
      ],
      "cw": 150,
      "ch": 76,
      "head": true,
      "size": 38,
      "rows": [
       [
        "A",
        "B",
        "Carry",
        "Sum"
       ],
       [
        0,
        0,
        0,
        0
       ],
       [
        0,
        1,
        0,
        1
       ],
       [
        1,
        0,
        0,
        1
       ],
       [
        1,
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
     "text": "1 + 1 = 10₂ (two): write 0, carry 1",
     "kind": "eq",
     "hi": [
      "row4"
     ]
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "The half adder",
   "diagram": {
    "w": 860,
    "h": 500,
    "parts": [
     {
      "k": "label",
      "at": [
       70,
       135
      ],
      "s": "A",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       70,
       405
      ],
      "s": "B",
      "size": 40,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        125
       ],
       [
        392,
        125
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        250,
        125
       ],
       [
        250,
        345
       ],
       [
        400,
        345
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        395
       ],
       [
        400,
        395
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        310,
        395
       ],
       [
        310,
        175
       ],
       [
        392,
        175
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       250,
       125
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       310,
       395
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "gate",
      "at": [
       450,
       150
      ],
      "type": "XOR",
      "id": "gx"
     },
     {
      "k": "gate",
      "at": [
       450,
       370
      ],
      "type": "AND",
      "id": "ga"
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        150
       ],
       [
        660,
        150
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        495,
        370
       ],
       [
        660,
        370
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       680,
       160
      ],
      "s": "Sum",
      "size": 36,
      "color": "#1a7f4b",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       680,
       380
      ],
      "s": "Carry",
      "size": 36,
      "color": "#1a7f4b",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       240
      ],
      "s": "Sum = A XOR B",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       470
      ],
      "s": "Carry = A AND B",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k2",
     "text": "Sum = 1 when exactly one input is 1 → XOR",
     "kind": "bullet",
     "hi": [
      "gx"
     ]
    },
    {
     "at": "k3",
     "text": "Carry = 1 when both are 1 → AND",
     "kind": "good",
     "hi": [
      "ga"
     ]
    }
   ],
   "from": "k2"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The full adder",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       300,
       60
      ],
      "w": 260,
      "h": 260,
      "text": "full adder",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#6b3fc4"
     },
     {
      "k": "arrow",
      "a": [
       150,
       120
      ],
      "b": [
       300,
       120
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "arrow",
      "a": [
       150,
       190
      ],
      "b": [
       300,
       190
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "arrow",
      "a": [
       150,
       260
      ],
      "b": [
       300,
       260
      ],
      "color": "#b3402e",
      "label": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       140,
       130
      ],
      "s": "A",
      "size": 34,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       140,
       200
      ],
      "s": "B",
      "size": 34,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       140,
       270
      ],
      "s": "Carry in",
      "size": 30,
      "color": "#b3402e",
      "align": "right",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       560,
       140
      ],
      "b": [
       700,
       140
      ],
      "color": "#1a7f4b",
      "label": null
     },
     {
      "k": "arrow",
      "a": [
       560,
       240
      ],
      "b": [
       700,
       240
      ],
      "color": "#1a7f4b",
      "label": null
     },
     {
      "k": "label",
      "at": [
       712,
       150
      ],
      "s": "Sum",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       712,
       250
      ],
      "s": "Carry out",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       430,
       400
      ],
      "s": "Sum = A ⊕ B ⊕ Cin  (odd number of 1s)",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       470
      ],
      "s": "Cout = AB + Cin(A ⊕ B)  (two or more 1s)",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Full adder: A, B and carry in",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "Sum = 1 for an odd number of 1s",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "Carry out = 1 for two or more 1s",
     "kind": "eq"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "11 + 01",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "rect",
      "at": [
       130,
       190
      ],
      "w": 220,
      "h": 150,
      "text": "full adder",
      "fill": "#ece4fb",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "rect",
      "at": [
       520,
       190
      ],
      "w": 220,
      "h": 150,
      "text": "full adder",
      "fill": "#ece4fb",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       240,
       120
      ],
      "s": "A₁ = 1   B₁ = 0",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       630,
       120
      ],
      "s": "A₀ = 1   B₀ = 1",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "arrow",
      "a": [
       240,
       135
      ],
      "b": [
       240,
       188
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "arrow",
      "a": [
       630,
       135
      ],
      "b": [
       630,
       188
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "label",
      "at": [
       780,
       275
      ],
      "s": "Cin = 0",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       520,
       265
      ],
      "b": [
       352,
       265
      ],
      "color": "#b3402e",
      "label": "carry 1",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       630,
       342
      ],
      "b": [
       630,
       400
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       630,
       440
      ],
      "s": "Sum₀ = 0",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       240,
       342
      ],
      "b": [
       240,
       400
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       240,
       440
      ],
      "s": "Sum₁ = 0",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       130,
       265
      ],
      "b": [
       40,
       265
      ],
      "color": "#b3402e",
      "label": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       30,
       315
      ],
      "s": "Cout = 1",
      "size": 28,
      "color": "#b3402e",
      "align": "left",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       180,
       470
      ],
      "w": 500,
      "h": 70,
      "text": "11 + 01 = 100₂  (3 + 1 = 4)",
      "fill": "#bfe5c9",
      "size": 36,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s4",
     "text": "Right: 1 + 1 = 0, carry 1",
     "kind": "eq"
    },
    {
     "at": "s5",
     "text": "Left: 1 + 0 + 1 = 0, carry 1",
     "kind": "eq"
    },
    {
     "at": "s6",
     "text": "11 + 01 = 100 (3 + 1 = 4)",
     "kind": "answer"
    }
   ],
   "from": "s4"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Same as column addition in base ten: digits + carry from the right",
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
     "text": "✗ Sum = A OR B   ✓ Sum = A XOR B (1 + 1 → 0)",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Drop the last carry   ✓ 2 bits + 2 bits can give 3 bits",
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
    "h": 560,
    "parts": [
     {
      "k": "rect",
      "at": [
       130,
       190
      ],
      "w": 220,
      "h": 150,
      "text": "full adder",
      "fill": "#ece4fb",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "rect",
      "at": [
       520,
       190
      ],
      "w": 220,
      "h": 150,
      "text": "full adder",
      "fill": "#ece4fb",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       240,
       120
      ],
      "s": "A₁ = 1   B₁ = 1",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       630,
       120
      ],
      "s": "A₀ = 0   B₀ = 1",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "arrow",
      "a": [
       240,
       135
      ],
      "b": [
       240,
       188
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "arrow",
      "a": [
       630,
       135
      ],
      "b": [
       630,
       188
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "label",
      "at": [
       780,
       275
      ],
      "s": "Cin = 0",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       520,
       265
      ],
      "b": [
       352,
       265
      ],
      "color": "#b3402e",
      "label": "carry 0",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       630,
       342
      ],
      "b": [
       630,
       400
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       630,
       440
      ],
      "s": "Sum₀ = 1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       240,
       342
      ],
      "b": [
       240,
       400
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       240,
       440
      ],
      "s": "Sum₁ = 0",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       130,
       265
      ],
      "b": [
       40,
       265
      ],
      "color": "#b3402e",
      "label": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       30,
       315
      ],
      "s": "Cout = 1",
      "size": 28,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       180,
       470
      ],
      "w": 500,
      "h": 70,
      "text": "10 + 11 = 101₂  (2 + 3 = 5)",
      "fill": "#bfe5c9",
      "size": 36,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Two full adders: 10 + 11 → sum bits? final carry?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Right: 0 + 1 = 1 · Left: 1 + 1 = 0, carry 1",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "10 + 11 = 101 (2 + 3 = 5)",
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
     "text": "Sum = XOR · carry = AND · full adder adds carry in · chain carries left",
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
