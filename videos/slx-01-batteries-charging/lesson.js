window.LESSON = {
 "title": "Batteries, Step by Step",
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
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       60
      ],
      "w": 330,
      "h": 170,
      "text": "USB charger",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       195,
       290
      ],
      "s": "5 V · 2 A",
      "size": 40,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       380,
       145
      ],
      "b": [
       480,
       145
      ],
      "color": "#5f5a70",
      "label": null
     },
     {
      "k": "rect",
      "at": [
       500,
       40
      ],
      "w": 330,
      "h": 210,
      "text": "phone battery",
      "fill": "#d4e1fa",
      "size": 36,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       665,
       290
      ],
      "s": "3000 mAh · 3.7 V",
      "size": 40,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Charger 5 V 2 A · battery 3000 mAh → how long?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "3000 mAh at 3.7 V · charger 5 V, 2 A → charging time?",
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
     "text": "Battery → energy (Wh) · charger → power (W) · energy ÷ power · allow for losses",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Cells in series",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        40,
        250
       ],
       [
        40,
        450
       ],
       [
        720,
        450
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        450
       ],
       [
        720,
        400
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       720,
       340
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       130,
       250
      ],
      "r": 80,
      "fill": "#f7e26b",
      "text": "0.9 V",
      "size": 32
     },
     {
      "k": "wire",
      "pts": [
       [
        210,
        250
       ],
       [
        250,
        250
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       330,
       250
      ],
      "r": 80,
      "fill": "#f7e26b",
      "text": "0.9 V",
      "size": 32,
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        410,
        250
       ],
       [
        450,
        250
       ]
      ],
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       530,
       250
      ],
      "r": 80,
      "fill": "#f7e26b",
      "text": "0.9 V",
      "size": 32,
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
        250
       ],
       [
        720,
        250
       ],
       [
        720,
        280
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        40,
        250
       ],
       [
        50,
        250
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        280
       ],
       [
        720,
        316.0
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        364.0
       ],
       [
        720,
        400
       ]
      ],
      "show": 1
     },
     {
      "k": "poly",
      "pts": [
       [
        692,
        316.0
       ],
       [
        748,
        316.0
       ],
       [
        720,
        362.0
       ]
      ],
      "color": "#b3402e",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        692,
        364.0
       ],
       [
        748,
        364.0
       ]
      ],
      "w": 7,
      "color": "#2a2440",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       754,
       334.0
      ],
      "b": [
       786,
       306.0
      ],
      "color": "#b3402e",
      "label": null,
      "show": 1,
      "head": 14
     },
     {
      "k": "arrow",
      "a": [
       760,
       354.0
      ],
      "b": [
       792,
       326.0
      ],
      "color": "#b3402e",
      "label": null,
      "show": 1,
      "head": 14
     },
     {
      "k": "label",
      "at": [
       804,
       350.0
      ],
      "s": "LED",
      "size": 28,
      "color": "#b3402e",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       130,
       140
      ],
      "s": "copper + zinc",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       400,
       510
      ],
      "s": "3 × 0.9 = 2.7 V: enough for a 2 V red LED",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Cell = two metals + electrolyte · lemon ≈ 0.9 V",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Series: voltages add · 3 lemons ≈ 2.7 V",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Series vs parallel",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       60
      ],
      "w": 90,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "rect",
      "at": [
       130,
       60
      ],
      "w": 90,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "rect",
      "at": [
       230,
       60
      ],
      "w": 90,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "rect",
      "at": [
       330,
       60
      ],
      "w": 90,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 30,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       225,
       225
      ],
      "s": "series: 6 V · 2000 mAh",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        470,
        285
       ],
       [
        840,
        285
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        470,
        455
       ],
       [
        840,
        455
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        525,
        285
       ],
       [
        525,
        305
       ]
      ],
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       490,
       305
      ],
      "w": 70,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 26,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        525,
        425
       ],
       [
        525,
        455
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        615,
        285
       ],
       [
        615,
        305
       ]
      ],
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       305
      ],
      "w": 70,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 26,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        615,
        425
       ],
       [
        615,
        455
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        705,
        285
       ],
       [
        705,
        305
       ]
      ],
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       670,
       305
      ],
      "w": 70,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 26,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        705,
        425
       ],
       [
        705,
        455
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        795,
        285
       ],
       [
        795,
        305
       ]
      ],
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       760,
       305
      ],
      "w": 70,
      "h": 120,
      "text": "1.5",
      "fill": "#d4e1fa",
      "size": 26,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        795,
        425
       ],
       [
        795,
        455
       ]
      ],
      "show": 0
     },
     {
      "k": "label",
      "at": [
       655,
       510
      ],
      "s": "parallel: 1.5 V · 8000 mAh",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "Parallel: same voltage, capacities add",
     "kind": "bullet"
    },
    {
     "at": "k4",
     "text": "4 × AA (1.5 V, 2000 mAh): series 6 V · parallel 8000 mAh",
     "kind": "good"
    }
   ],
   "from": "k3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Energy ÷ power",
   "diagram": {
    "w": 860,
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 86,
      "text": "energy: 3 Ah × 3.7 V = 11.1 Wh",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       20,
       126
      ],
      "w": 820,
      "h": 86,
      "text": "charger power: 5 V × 2 A = 10 W",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#6b3fc4",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       20,
       262
      ],
      "s": "charging time",
      "size": 28,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       20,
       280
      ],
      "w": 555,
      "h": 74,
      "text": "11.1 ÷ 10 ≈ 1.1 h (ideal)",
      "fill": "#bfe5c9",
      "size": 30,
      "tc": "#1a7f4b",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       20,
       380
      ],
      "w": 695,
      "h": 74,
      "text": "80%: 11.1 ÷ 8 ≈ 1.4 h",
      "fill": "#fbd7a8",
      "size": 30,
      "tc": "#b3402e",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "3000 mAh = 3 Ah → 3 Ah × 3.7 V = 11.1 Wh",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "5 V × 2 A = 10 W",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "11.1 Wh ÷ 10 W ≈ 1.1 h (ideal)",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "80% efficient → 8 W → ≈ 1.4 h",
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
     "text": "Energy ÷ rate = time · like miles ÷ miles per hour",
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
     "text": "✗ 3000 mAh ÷ 2 A   ✓ compare energy: Wh ÷ W",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Parallel adds volts   ✓ parallel adds capacity, series adds volts",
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
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 86,
      "text": "tablet battery: 6000 mAh · 3.7 V",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       20,
       126
      ],
      "w": 820,
      "h": 86,
      "text": "charger: 5 V · 3 A",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       20,
       250
      ],
      "w": 820,
      "h": 86,
      "text": "6 × 3.7 = 22.2 Wh · 5 × 3 = 15 W",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       360
      ],
      "w": 820,
      "h": 86,
      "text": "22.2 ÷ 15 ≈ 1.5 h · at 80%: 22.2 ÷ 12 ≈ 1.9 h",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "6000 mAh at 3.7 V · charger 5 V, 3 A → about how long?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "22.2 Wh · 15 W",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "≈ 1.5 h ideal · ≈ 1.9 h at 80%",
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
     "text": "Series adds V · parallel adds mAh · Wh = Ah × V · time = Wh ÷ W, then allow for losses",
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
