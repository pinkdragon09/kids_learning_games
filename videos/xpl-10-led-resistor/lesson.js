window.LESSON = {
 "title": "Choosing an LED Resistor, Step by Step",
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
      "k": "bat",
      "a": [
       100,
       470
      ],
      "b": [
       100,
       110
      ],
      "label": "9 V"
     },
     {
      "k": "R",
      "a": [
       100,
       110
      ],
      "b": [
       520,
       110
      ],
      "label": "R = ?"
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        560,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        266.0
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        314.0
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "poly",
      "pts": [
       [
        532,
        266.0
       ],
       [
        588,
        266.0
       ],
       [
        560,
        312.0
       ]
      ],
      "color": "#b3402e",
      "show": null
     },
     {
      "k": "wire",
      "pts": [
       [
        532,
        314.0
       ],
       [
        588,
        314.0
       ]
      ],
      "w": 7,
      "color": "#2a2440"
     },
     {
      "k": "arrow",
      "a": [
       594,
       284.0
      ],
      "b": [
       626,
       256.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "arrow",
      "a": [
       600,
       304.0
      ],
      "b": [
       632,
       276.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "label",
      "at": [
       644,
       300.0
      ],
      "s": "LED 2 V",
      "size": 28,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        470
       ],
       [
        100,
        470
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "LED straight on 9 V → burns out · one resistor saves it",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "9 V battery · red LED: 2 V, 20 mA → which resistor?",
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
     "text": "Voltage across R → ÷ current → standard value → color code",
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
     "text": "LED on: voltage nearly fixed (red ≈ 2 V)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Series loop: V_R = V_battery − V_LED",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "Standard values (… 330, 390 …) → round UP",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Ohm's law",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "bat",
      "a": [
       100,
       470
      ],
      "b": [
       100,
       110
      ],
      "label": "9 V"
     },
     {
      "k": "R",
      "a": [
       100,
       110
      ],
      "b": [
       520,
       110
      ],
      "label": "R = ?"
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        560,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        266.0
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        314.0
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "poly",
      "pts": [
       [
        532,
        266.0
       ],
       [
        588,
        266.0
       ],
       [
        560,
        312.0
       ]
      ],
      "color": "#b3402e",
      "show": null
     },
     {
      "k": "wire",
      "pts": [
       [
        532,
        314.0
       ],
       [
        588,
        314.0
       ]
      ],
      "w": 7,
      "color": "#2a2440"
     },
     {
      "k": "arrow",
      "a": [
       594,
       284.0
      ],
      "b": [
       626,
       256.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "arrow",
      "a": [
       600,
       304.0
      ],
      "b": [
       632,
       276.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "label",
      "at": [
       644,
       300.0
      ],
      "s": "LED 2 V",
      "size": 28,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        470
       ],
       [
        100,
        470
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       340,
       200
      ],
      "s": "9 − 2 = 7 V across R",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       400
      ],
      "s": "7 ÷ 0.020 = 350 Ω",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "V_R = 9 − 2 = 7 V",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "R = 7 V ÷ 0.020 A = 350 Ω",
     "kind": "eq"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Pick a real resistor",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "label",
      "at": [
       430,
       30
      ],
      "s": "standard values: … 270 · 330 · 390 · 470 …",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       430,
       90
      ],
      "s": "350 Ω → round UP → 390 Ω",
      "size": 36,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        210
       ],
       [
        220,
        210
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        210
       ],
       [
        740,
        210
       ]
      ],
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       220,
       150
      ],
      "w": 420,
      "h": 120,
      "text": null,
      "fill": "#f3dfb6",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       280,
       150
      ],
      "w": 50,
      "h": 120,
      "text": null,
      "fill": "#f08a24",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       305,
       310
      ],
      "s": "3",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       370,
       150
      ],
      "w": 50,
      "h": 120,
      "text": null,
      "fill": "#ffffff",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       395,
       310
      ],
      "s": "9",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       460,
       150
      ],
      "w": 50,
      "h": 120,
      "text": null,
      "fill": "#8b5a2b",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       485,
       310
      ],
      "s": "× 10",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       560,
       150
      ],
      "w": 30,
      "h": 120,
      "text": null,
      "fill": "#c9a227",
      "size": 30,
      "tc": null,
      "stroke": false,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "Round up: 390 Ω → I ≈ 18 mA (safe)",
     "kind": "answer"
    },
    {
     "at": "s4",
     "text": "Orange 3 · white 9 · brown × 10 = 390 Ω",
     "kind": "good"
    }
   ],
   "from": "s3"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "A little more voltage → LED current shoots up · R keeps it steady",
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
     "text": "✗ 9 V ÷ 0.02 A   ✓ (9 − 2) V ÷ 0.02 A",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 7 ÷ 20   ✓ 20 mA = 0.020 A",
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
      "k": "bat",
      "a": [
       100,
       470
      ],
      "b": [
       100,
       110
      ],
      "label": "5 V"
     },
     {
      "k": "R",
      "a": [
       100,
       110
      ],
      "b": [
       520,
       110
      ],
      "label": "R = ?"
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        560,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        266.0
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        314.0
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "poly",
      "pts": [
       [
        532,
        266.0
       ],
       [
        588,
        266.0
       ],
       [
        560,
        312.0
       ]
      ],
      "color": "#b3402e",
      "show": null
     },
     {
      "k": "wire",
      "pts": [
       [
        532,
        314.0
       ],
       [
        588,
        314.0
       ]
      ],
      "w": 7,
      "color": "#2a2440"
     },
     {
      "k": "arrow",
      "a": [
       594,
       284.0
      ],
      "b": [
       626,
       256.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "arrow",
      "a": [
       600,
       304.0
      ],
      "b": [
       632,
       276.0
      ],
      "color": "#b3402e",
      "label": null,
      "head": 14
     },
     {
      "k": "label",
      "at": [
       644,
       300.0
      ],
      "s": "LED 2 V",
      "size": 28,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        470
       ],
       [
        100,
        470
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       340,
       200
      ],
      "s": "3 V ÷ 0.015 A = 200 Ω",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       340,
       400
      ],
      "s": "→ 220 Ω: red, red, brown",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "5 V supply · LED 2 V, 15 mA → resistor? standard value? colors?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "(5 − 2) ÷ 0.015 = 200 Ω",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "Round up → 220 Ω: red, red, brown",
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
     "text": "R = (V_supply − V_LED) ÷ I (in amps) · round up to a standard value",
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
