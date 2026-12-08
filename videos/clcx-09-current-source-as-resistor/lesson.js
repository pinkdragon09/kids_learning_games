window.LESSON = {
 "title": "The Current Source That Is Secretly a Resistor",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 9  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 640,
    "h": 300,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        260
       ],
       [
        60,
        40
       ],
       [
        160,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "Rt",
      "a": [
       160,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "200 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        560,
        40
       ],
       [
        560,
        80
       ]
      ]
     },
     {
      "k": "fuse",
      "id": "src",
      "a": [
       560,
       80
      ],
      "b": [
       560,
       220
      ],
      "label": "I = k·V_B",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        220
       ],
       [
        560,
        260
       ],
       [
        60,
        260
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       90
      ],
      "b": [
       60,
       210
      ],
      "label": "3.0 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       470,
       18
      ],
      "s": "B",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       560,
       40
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "A current source that watches its own voltage. Find V_B.",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "3.0 V → 200 Ω → B · source: I = k·V_B, k = 5 mS",
     "kind": "note",
     "hi": [
      "src"
     ]
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "items": [
    {
     "at": "strat1",
     "text": "I ∝ V is what a resistor does → swap in a resistor → voltage divider",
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
     "text": "Ohm's law: I = V ÷ R (current ∝ voltage)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Siemens (S) = 1/Ω · 5 mS = 0.005 A per volt",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Divider: series resistors share V in proportion to R",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Unmask the resistor",
   "diagram": {
    "w": 640,
    "h": 300,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        260
       ],
       [
        60,
        40
       ],
       [
        160,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "Rt",
      "a": [
       160,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "200 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        560,
        40
       ],
       [
        560,
        80
       ]
      ]
     },
     {
      "k": "fuse",
      "id": "src",
      "a": [
       560,
       80
      ],
      "b": [
       560,
       220
      ],
      "label": "I = k·V_B",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        220
       ],
       [
        560,
        260
       ],
       [
        60,
        260
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       90
      ],
      "b": [
       60,
       210
      ],
      "label": "3.0 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       470,
       18
      ],
      "s": "B",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       560,
       40
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "I = kV  and  I = V/R  →  R = 1/k",
     "hi": [
      "src"
     ]
    },
    {
     "at": "s2",
     "text": "R = 1 ÷ 0.005 = 200 Ω",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Now it's a voltage divider",
   "diagram": {
    "w": 640,
    "h": 300,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        260
       ],
       [
        60,
        40
       ],
       [
        160,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "Rt",
      "a": [
       160,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "200 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        560,
        40
       ],
       [
        560,
        80
       ]
      ]
     },
     {
      "k": "R",
      "id": "Rb",
      "a": [
       560,
       80
      ],
      "b": [
       560,
       220
      ],
      "label": "1/k = 200 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        220
       ],
       [
        560,
        260
       ],
       [
        60,
        260
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       90
      ],
      "b": [
       60,
       210
      ],
      "label": "3.0 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       470,
       18
      ],
      "s": "B",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       560,
       40
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "200 Ω on top, 200 Ω on the bottom",
     "hi": [
      "Rt",
      "Rb"
     ]
    },
    {
     "at": "s4",
     "text": "V_B = 3.0 × 200 ÷ 400 = 1.5 V",
     "kind": "answer"
    },
    {
     "at": "s5",
     "text": "Source: 0.005 × 1.5 = 7.5 mA",
     "hi": [
      "Rb"
     ]
    },
    {
     "at": "s6",
     "text": "Top: 1.5 V ÷ 200 Ω = 7.5 mA ✓",
     "hi": [
      "Rt"
     ]
    }
   ],
   "from": "s3"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "The circuit only 'sees' how I relates to V: I ∝ V behaves exactly like a resistor",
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
     "text": "✗ Fixed current   ✓ The current changes with V_B",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ R = 5 Ω   ✓ R = 1/k = 200 Ω",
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
     "text": "Same circuit, k = 10 mS. Find V_B.",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "R = 1 ÷ 0.01 = 100 Ω → 200 Ω on top, 100 Ω below"
    },
    {
     "at": "ans2",
     "text": "V_B = 3 × 100 ÷ 300 = 1.0 V ✓ (10 mA both)",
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
     "text": "I ∝ V → resistor in disguise · R = 1/k · solve, then check the currents",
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
