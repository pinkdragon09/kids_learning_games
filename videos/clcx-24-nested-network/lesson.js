window.LESSON = {
 "title": "Peel a Nested Network, Layer by Layer",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 24  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 24",
   "diagram": {
    "w": 860,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        430,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       310,
       40
      ],
      "b": [
       310,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       430,
       40
      ],
      "b": [
       580,
       40
      ],
      "label": "R3 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        40
       ],
       [
        790,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       630,
       40
      ],
      "b": [
       630,
       340
      ],
      "label": "R4 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R5",
      "a": [
       790,
       40
      ],
      "b": [
       790,
       140
      ],
      "label": "R5 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R6",
      "a": [
       790,
       140
      ],
      "b": [
       790,
       240
      ],
      "label": "R6 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R7",
      "a": [
       790,
       240
      ],
      "b": [
       790,
       340
      ],
      "label": "R7 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       340
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Find R_eq, V across R6, and the energy in 2 hours",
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
     "text": "Series: R = R₁ + R₂ + …",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "Parallel: same voltage; two equal R → R/2",
     "kind": "bullet"
    },
    {
     "at": "idea3",
     "text": "Nested circuits: start FARTHEST from the battery",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The circuit",
   "diagram": {
    "w": 860,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        430,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       310,
       40
      ],
      "b": [
       310,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       430,
       40
      ],
      "b": [
       580,
       40
      ],
      "label": "R3 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        40
       ],
       [
        790,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       630,
       40
      ],
      "b": [
       630,
       340
      ],
      "label": "R4 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R5",
      "a": [
       790,
       40
      ],
      "b": [
       790,
       140
      ],
      "label": "R5 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R6",
      "a": [
       790,
       140
      ],
      "b": [
       790,
       240
      ],
      "label": "R6 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R7",
      "a": [
       790,
       240
      ],
      "b": [
       790,
       340
      ],
      "label": "R7 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       340
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "q",
     "text": "12 V, R1 = 2, R2 = 12, R3 = 6, R4 = 12, R5–R7 = 4 Ω",
     "kind": "note"
    },
    {
     "at": "plan",
     "text": "Plan: shrink inside → out, then split back down",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "R5 + R6 + R7 = 4 + 4 + 4 = 12 Ω",
     "hi": [
      "R5",
      "R6",
      "R7"
     ]
    },
    {
     "at": "s2",
     "text": "R4 || 12 = 12 || 12 = 6 Ω",
     "hi": [
      "R4",
      "R5",
      "R6",
      "R7"
     ]
    }
   ],
   "from": "q"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Redraw and keep shrinking",
   "diagram": {
    "w": 760,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        430,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       310,
       40
      ],
      "b": [
       310,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       430,
       40
      ],
      "b": [
       580,
       40
      ],
      "label": "R3 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        40
       ],
       [
        680,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "X",
      "a": [
       680,
       40
      ],
      "b": [
       680,
       340
      ],
      "label": "6 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        680,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "R3 + 6 = 6 + 6 = 12 Ω",
     "hi": [
      "R3",
      "X"
     ]
    }
   ],
   "from": "s3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Redraw again",
   "diagram": {
    "w": 640,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        560,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       360,
       40
      ],
      "b": [
       360,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "Y",
      "a": [
       560,
       40
      ],
      "b": [
       560,
       340
      ],
      "label": "12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s4",
     "text": "R2 || 12 = 12 || 12 = 6 Ω",
     "hi": [
      "R2",
      "Y"
     ]
    }
   ],
   "from": "s4"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "One last series add",
   "diagram": {
    "w": 560,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        140,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       140,
       40
      ],
      "b": [
       300,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        40
       ],
       [
        480,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "Z",
      "a": [
       480,
       40
      ],
      "b": [
       480,
       340
      ],
      "label": "6 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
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
     "at": "s5",
     "text": "R_eq = 2 + 6 = 8 Ω",
     "hi": [
      "R1",
      "Z"
     ]
    },
    {
     "at": "s6",
     "text": "I = 12 V ÷ 8 Ω = 1.5 A",
     "notes": [
      [
       220,
       100,
       "1.5 A"
      ]
     ]
    }
   ],
   "from": "s5"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Now split the current back down",
   "diagram": {
    "w": 860,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        430,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       310,
       40
      ],
      "b": [
       310,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       430,
       40
      ],
      "b": [
       580,
       40
      ],
      "label": "R3 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        40
       ],
       [
        790,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       630,
       40
      ],
      "b": [
       630,
       340
      ],
      "label": "R4 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R5",
      "a": [
       790,
       40
      ],
      "b": [
       790,
       140
      ],
      "label": "R5 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R6",
      "a": [
       790,
       140
      ],
      "b": [
       790,
       240
      ],
      "label": "R6 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R7",
      "a": [
       790,
       240
      ],
      "b": [
       790,
       340
      ],
      "label": "R7 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       340
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s7",
     "text": "Split 1: 12 Ω vs 12 Ω → 0.75 A each",
     "hi": [
      "R2",
      "R3"
     ],
     "notes": [
      [
       370,
       200,
       "0.75 A"
      ],
      [
       505,
       90,
       "0.75 A"
      ]
     ]
    },
    {
     "at": "s8",
     "text": "Split 2: 12 Ω vs 12 Ω → 0.375 A each",
     "hi": [
      "R4",
      "R5",
      "R6",
      "R7"
     ],
     "notes": [
      [
       700,
       200,
       "0.375 A"
      ]
     ]
    },
    {
     "at": "s9",
     "text": "V₆ = 0.375 A × 4 Ω = 1.5 V",
     "hi": [
      "R6"
     ]
    },
    {
     "at": "s10",
     "text": "E = 12 V × 1.5 A × 7200 s = 129 600 J ≈ 130 kJ"
    }
   ],
   "from": "s7"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "A combined block gives the SAME voltage and current to the rest of the circuit",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "So: swap blocks → solve the easy circuit → unpack",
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
     "text": "✗ E = V × t   ✓ E = P × t = V × I × t",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Mixing up series and parallel: trace where each end connects",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "diagram": {
    "w": 860,
    "h": 380,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        340
       ],
       [
        60,
        40
       ],
       [
        120,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R1",
      "a": [
       120,
       40
      ],
      "b": [
       240,
       40
      ],
      "label": "R1 2 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        240,
        40
       ],
       [
        430,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       310,
       40
      ],
      "b": [
       310,
       340
      ],
      "label": "R2 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       430,
       40
      ],
      "b": [
       580,
       40
      ],
      "label": "R3 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        580,
        40
       ],
       [
        790,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       630,
       40
      ],
      "b": [
       630,
       340
      ],
      "label": "R4 12 Ω",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R5",
      "a": [
       790,
       40
      ],
      "b": [
       790,
       140
      ],
      "label": "R5 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R6",
      "a": [
       790,
       140
      ],
      "b": [
       790,
       240
      ],
      "label": "R6 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "R",
      "id": "R7",
      "a": [
       790,
       240
      ],
      "b": [
       790,
       340
      ],
      "label": "R7 4",
      "labelOff": [
       -36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        340
       ],
       [
        60,
        340
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       120
      ],
      "b": [
       60,
       260
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       310,
       340
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       630,
       340
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Same circuit, 24 V battery. V across R6? Total power?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "R_eq still 8 Ω → I = 24 ÷ 8 = 3 A"
    },
    {
     "at": "ans2",
     "text": "V₆ = 3 V,  P = 24 × 3 = 72 W",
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
     "text": "Peel inside → out · solve the easy circuit · unpack to find each current",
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
