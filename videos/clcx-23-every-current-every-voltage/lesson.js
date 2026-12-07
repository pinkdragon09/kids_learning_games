window.LESSON = {
 "title": "Every Current, Every Voltage: A Full Circuit Analysis",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 23  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 23",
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
      "label": "R1 4 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        40
       ],
       [
        660,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       340
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       660,
       40
      ],
      "b": [
       660,
       190
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       660,
       190
      ],
      "b": [
       660,
       340
      ],
      "label": "R4 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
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
       110
      ],
      "b": [
       60,
       270
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       370,
       12
      ],
      "s": "point 1",
      "size": 28,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       720,
       190
      ],
      "s": "point 2",
      "size": 28,
      "align": "left",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       370,
       40
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       660,
       190
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Find EVERYTHING: R_eq, every current, every voltage",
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
     "text": "Tools: V = IR · series adds · parallel shares voltage",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "Check: KCL (in = out) · KVL (loop sums to 0)",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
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
      "label": "R1 4 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        40
       ],
       [
        660,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       340
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       660,
       40
      ],
      "b": [
       660,
       190
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       660,
       190
      ],
      "b": [
       660,
       340
      ],
      "label": "R4 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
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
       110
      ],
      "b": [
       60,
       270
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       370,
       12
      ],
      "s": "point 1",
      "size": 28,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       720,
       190
      ],
      "s": "point 2",
      "size": 28,
      "align": "left",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       370,
       40
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       660,
       190
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "plan",
     "text": "Plan: total current → voltage at each point",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "R3 + R4 = 12 Ω;  6 || 12 = 72/18 = 4 Ω",
     "hi": [
      "R2",
      "R3",
      "R4"
     ]
    },
    {
     "at": "s2",
     "text": "R_eq = 4 + 4 = 8 Ω"
    },
    {
     "at": "s3",
     "text": "I = 12 ÷ 8 = 1.5 A",
     "hi": [
      "R1"
     ],
     "notes": [
      [
       220,
       100,
       "1.5 A"
      ]
     ]
    },
    {
     "at": "s4",
     "text": "V_R1 = 1.5 × 4 = 6 V → point 1 = 6 V",
     "hi": [
      "R1"
     ]
    },
    {
     "at": "s5",
     "text": "I₂ = 6 V ÷ 6 Ω = 1 A",
     "hi": [
      "R2"
     ],
     "notes": [
      [
       520,
       190,
       "1 A"
      ]
     ]
    },
    {
     "at": "s6",
     "text": "I₃ = I₄ = 6 V ÷ 12 Ω = 0.5 A",
     "hi": [
      "R3",
      "R4"
     ],
     "notes": [
      [
       580,
       110,
       "0.5 A"
      ]
     ]
    },
    {
     "at": "s7",
     "text": "V_R4 = 0.5 × 6 = 3 V → point 2 = 3 V",
     "hi": [
      "R4"
     ]
    }
   ],
   "from": "q"
  },
  {
   "section": "CHECK WITH KIRCHHOFF",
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
      "label": "R1 4 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        40
       ],
       [
        660,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       340
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       660,
       40
      ],
      "b": [
       660,
       190
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       660,
       190
      ],
      "b": [
       660,
       340
      ],
      "label": "R4 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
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
       110
      ],
      "b": [
       60,
       270
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       370,
       12
      ],
      "s": "point 1",
      "size": 28,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       720,
       190
      ],
      "s": "point 2",
      "size": 28,
      "align": "left",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       370,
       40
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       660,
       190
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       340
      ]
     }
    ]
   },
   "items": [
    {
     "at": "c1",
     "text": "KCL at point 1: 1.5 A in = 1 A + 0.5 A out ✓",
     "kind": "good"
    },
    {
     "at": "c2",
     "text": "KVL: +12 − 6 − 3 − 3 = 0 ✓",
     "kind": "good"
    }
   ],
   "from": "c1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "Know each point's voltage → each current is Ohm's law on ONE resistor",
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
     "text": "✗ Putting the full 12 V across the parallel part (it only gets 6 V)",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Splitting current equally between unequal branches",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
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
      "label": "R1 4 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        40
       ],
       [
        660,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       340
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       660,
       40
      ],
      "b": [
       660,
       190
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "R",
      "id": "R4",
      "a": [
       660,
       190
      ],
      "b": [
       660,
       340
      ],
      "label": "R4 6 Ω",
      "labelOff": [
       -46,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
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
       110
      ],
      "b": [
       60,
       270
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "label",
      "at": [
       370,
       12
      ],
      "s": "point 1",
      "size": 28,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       720,
       190
      ],
      "s": "point 2",
      "size": 28,
      "align": "left",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       370,
       40
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       660,
       190
      ],
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       340
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "R1 = 2 Ω, battery 18 V. Total I? I through R3? Point 1?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "R_eq = 2 + 4 = 6 Ω → I = 3 A"
    },
    {
     "at": "ans2",
     "text": "Point 1 = 18 − 6 = 12 V,  I₃ = 12 ÷ 12 = 1 A",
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
     "text": "Total current → point voltages → Ohm's law per resistor → check with Kirchhoff",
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
