window.LESSON = {
 "title": "Charge Two Capacitors, Then Share: Where Does the Energy Go?",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 42  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 42",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        320
       ],
       [
        60,
        40
       ],
       [
        200,
        40
       ]
      ]
     },
     {
      "k": "C",
      "id": "C1",
      "a": [
       200,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "C1 2 µF"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        580,
        40
       ],
       [
        580,
        100
       ]
      ]
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       580,
       100
      ],
      "b": [
       580,
       260
      ],
      "label": "C2 4 µF",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        260
       ],
       [
        580,
        320
       ],
       [
        60,
        320
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       110
      ],
      "b": [
       60,
       250
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Charge is conserved… but energy disappears. Where?",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        320
       ],
       [
        60,
        40
       ],
       [
        200,
        40
       ]
      ]
     },
     {
      "k": "C",
      "id": "C1",
      "a": [
       200,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "C1 2 µF"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        580,
        40
       ],
       [
        580,
        100
       ]
      ]
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       580,
       100
      ],
      "b": [
       580,
       260
      ],
      "label": "C2 4 µF",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        260
       ],
       [
        580,
        320
       ],
       [
        60,
        320
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       110
      ],
      "b": [
       60,
       250
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     }
    ]
   },
   "items": [
    {
     "at": "idea1",
     "text": "Series: same charge Q on every capacitor",
     "kind": "bullet",
     "hi": [
      "C1",
      "C2"
     ]
    },
    {
     "at": "idea2",
     "text": "Voltage splits: smaller C → bigger V",
     "kind": "bullet"
    },
    {
     "at": "idea3",
     "text": "Energy U = ½ C V²",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Part 1: charging",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        320
       ],
       [
        60,
        40
       ],
       [
        200,
        40
       ]
      ]
     },
     {
      "k": "C",
      "id": "C1",
      "a": [
       200,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "C1 2 µF"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        580,
        40
       ],
       [
        580,
        100
       ]
      ]
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       580,
       100
      ],
      "b": [
       580,
       260
      ],
      "label": "C2 4 µF",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        260
       ],
       [
        580,
        320
       ],
       [
        60,
        320
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       110
      ],
      "b": [
       60,
       250
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     }
    ]
   },
   "items": [
    {
     "at": "plan",
     "text": "Plan: series Q and V → charge conservation",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "C_s = (2 × 4) ÷ (2 + 4) = 4/3 µF"
    },
    {
     "at": "s2",
     "text": "Q = 4/3 µF × 12 V = 16 µC",
     "hi": [
      "C1",
      "C2"
     ]
    },
    {
     "at": "s3",
     "text": "V₁ = 16 ÷ 2 = 8 V,  V₂ = 16 ÷ 4 = 4 V  (8 + 4 = 12 ✓)",
     "hi": [
      "C1"
     ]
    }
   ],
   "from": "q"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Part 2: sharing",
   "diagram": {
    "w": 700,
    "h": 360,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        160,
        60
       ],
       [
        540,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        160,
        300
       ],
       [
        540,
        300
       ]
      ]
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       160,
       60
      ],
      "b": [
       160,
       300
      ],
      "label": "C2 4 µF",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "C",
      "id": "C3",
      "a": [
       540,
       60
      ],
      "b": [
       540,
       300
      ],
      "label": "C3 4 µF",
      "labelOff": [
       50,
       0
      ]
     },
     {
      "k": "arrow",
      "a": [
       260,
       120
      ],
      "b": [
       440,
       120
      ],
      "color": "#e0762a",
      "label": "charge flows",
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "s4",
     "text": "Q stays 16 µC, spread over 4 + 4 = 8 µF",
     "hi": [
      "C2",
      "C3"
     ]
    },
    {
     "at": "s5",
     "text": "V = 16 µC ÷ 8 µF = 2 V"
    },
    {
     "at": "s6",
     "text": "U before = ½ × 4 µF × 4² = 32 µJ"
    },
    {
     "at": "s7",
     "text": "U after = ½ × 8 µF × 2² = 16 µJ  → 16 µJ lost!",
     "kind": "answer"
    }
   ],
   "from": "s4"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "Connecting them → a burst of current through the wires",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "Wire resistance → heat (+ a little radio wave). Charge conserved, energy not.",
     "kind": "bullet"
    },
    {
     "at": "why3",
     "text": "Equal empty capacitor → exactly HALF the energy lost, whatever R is",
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
     "text": "✗ Conserving energy when capacitors share → use charge",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Equal voltages in series → equal CHARGES",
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
      "k": "wire",
      "pts": [
       [
        60,
        320
       ],
       [
        60,
        40
       ],
       [
        200,
        40
       ]
      ]
     },
     {
      "k": "C",
      "id": "C1",
      "a": [
       200,
       40
      ],
      "b": [
       400,
       40
      ],
      "label": "C1 2 µF"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        40
       ],
       [
        580,
        40
       ],
       [
        580,
        100
       ]
      ]
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       580,
       100
      ],
      "b": [
       580,
       260
      ],
      "label": "C2 4 µF",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        260
       ],
       [
        580,
        320
       ],
       [
        60,
        320
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       110
      ],
      "b": [
       60,
       250
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "12 V charges 3 µF + 6 µF in series; the 6 µF then shares with an empty 2 µF",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "C_s = 2 µF → Q = 24 µC; the 6 µF has 4 V"
    },
    {
     "at": "ans2",
     "text": "V = 24 ÷ 8 = 3 V;  48 µJ → 36 µJ, 12 µJ lost",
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
     "text": "Series: equal Q · sharing: Q conserved, energy lost as heat",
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
