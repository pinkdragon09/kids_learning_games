window.LESSON = {
 "title": "What Is a Capacitor?",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "WHAT WE'LL LEARN",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       90,
       110
      ],
      "b": [
       90,
       470
      ],
      "label": "9 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        430,
        110
       ],
       [
        430,
        200
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        470
       ],
       [
        430,
        470
       ],
       [
        430,
        360
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        370,
        200
       ],
       [
        490,
        200
       ]
      ],
      "w": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        370,
        360
       ],
       [
        490,
        360
       ]
      ],
      "w": 12,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       560,
       285
      ],
      "s": "gap",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "flow",
      "pts": [
       [
        110,
        110
       ],
       [
        430,
        110
       ],
       [
        430,
        196
       ]
      ],
      "n": 8,
      "v": 150,
      "loop": false,
      "tau": 1.6,
      "dir": -1,
      "color": "#3b6fd8",
      "sign": "−",
      "r": 12
     },
     {
      "k": "flow",
      "pts": [
       [
        110,
        470
       ],
       [
        430,
        470
       ],
       [
        430,
        364
       ]
      ],
      "n": 8,
      "v": 150,
      "loop": false,
      "tau": 1.6,
      "dir": 1,
      "color": "#3b6fd8",
      "sign": "−",
      "r": 12
     },
     {
      "k": "hcharges",
      "x1": 380,
      "x2": 480,
      "yt": 226,
      "yb": 334,
      "n": 6,
      "f": "up",
      "tau": 1.6
     },
     {
      "k": "readout",
      "at": [
       700,
       160
      ],
      "fmt": "Q = {} µC",
      "a": 900,
      "dec": 0,
      "f": "up",
      "tau": 1.6,
      "label": "charge stored",
      "size": 30
     },
     {
      "k": "readout",
      "at": [
       700,
       400
      ],
      "fmt": "V = {} V",
      "a": 9,
      "dec": 1,
      "f": "up",
      "tau": 1.6,
      "label": "capacitor voltage",
      "size": 30
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "A camera flash stores energy in a capacitor",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "How it stores charge · farads · energy",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "head": "Plates fill up",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       90,
       110
      ],
      "b": [
       90,
       470
      ],
      "label": "9 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        430,
        110
       ],
       [
        430,
        200
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        470
       ],
       [
        430,
        470
       ],
       [
        430,
        360
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        370,
        200
       ],
       [
        490,
        200
       ]
      ],
      "w": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        370,
        360
       ],
       [
        490,
        360
       ]
      ],
      "w": 12,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       560,
       285
      ],
      "s": "gap",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "flow",
      "pts": [
       [
        110,
        110
       ],
       [
        430,
        110
       ],
       [
        430,
        196
       ]
      ],
      "n": 8,
      "v": 150,
      "loop": false,
      "tau": 1.6,
      "start": 1,
      "dir": -1,
      "color": "#3b6fd8",
      "sign": "−",
      "r": 12
     },
     {
      "k": "flow",
      "pts": [
       [
        110,
        470
       ],
       [
        430,
        470
       ],
       [
        430,
        364
       ]
      ],
      "n": 8,
      "v": 150,
      "loop": false,
      "tau": 1.6,
      "start": 1,
      "dir": 1,
      "color": "#3b6fd8",
      "sign": "−",
      "r": 12
     },
     {
      "k": "hcharges",
      "x1": 380,
      "x2": 480,
      "yt": 226,
      "yb": 334,
      "n": 6,
      "f": "up",
      "tau": 1.6,
      "start": 1
     },
     {
      "k": "readout",
      "at": [
       700,
       160
      ],
      "fmt": "Q = {} µC",
      "a": 900,
      "dec": 0,
      "f": "up",
      "tau": 1.6,
      "start": 1,
      "label": "charge stored",
      "size": 30
     },
     {
      "k": "readout",
      "at": [
       700,
       400
      ],
      "fmt": "V = {} V",
      "a": 9,
      "dec": 1,
      "f": "up",
      "tau": 1.6,
      "start": 1,
      "label": "capacitor voltage",
      "size": 30
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Two plates, a gap · no charge crosses",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Battery moves electrons from one plate to the other",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Plates push back → flow slows → stops when full",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Q = C × V",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       40
      ],
      "w": 820,
      "h": 110,
      "text": "Q = C × V",
      "fill": "#ece4fb",
      "size": 56,
      "tc": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       430,
       240
      ],
      "s": "1 F is huge: real capacitors are µF (10⁻⁶) or pF (10⁻¹²)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "k4",
     "text": "Charge = capacitance × voltage · µF, pF",
     "kind": "good"
    }
   ],
   "from": "k4"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "100 µF at 9 V",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 90,
      "text": "Q = C × V = 100 µF × 9 V = 900 µC",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       20,
       150
      ],
      "w": 820,
      "h": 90,
      "text": "E = ½ C V² = ½ × 100 µF × 81",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#6b3fc4",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       280
      ],
      "w": 820,
      "h": 90,
      "text": "E ≈ 4.05 mJ",
      "fill": "#bfe5c9",
      "size": 38,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Q = 100 µF × 9 V = 900 µC",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "E = ½ C V² = ½ × 100 µF × 81",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "E ≈ 4.05 mJ",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT MATTERS",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       10,
       30
      ],
      "w": 270,
      "h": 220,
      "text": null,
      "fill": "#fdf0b8",
      "size": 30,
      "tc": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       145.0,
       134.0
      ],
      "s": "camera flash",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       145.0,
       168.0
      ],
      "s": "dumps energy fast",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       295,
       30
      ],
      "w": 270,
      "h": 220,
      "text": null,
      "fill": "#d4e1fa",
      "size": 30,
      "tc": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430.0,
       134.0
      ],
      "s": "power supplies",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430.0,
       168.0
      ],
      "s": "smooth out bumps",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       580,
       30
      ],
      "w": 270,
      "h": 220,
      "text": null,
      "fill": "#bfe5c9",
      "size": 30,
      "tc": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       715.0,
       134.0
      ],
      "s": "keyboard keys",
      "size": 26,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       715.0,
       168.0
      ],
      "s": "press → C changes",
      "size": 26,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       330
      ],
      "s": "once full, it blocks steady DC: the current stops",
      "size": 30,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "u1",
     "text": "Flashes · smoothing power · keyboard keys",
     "kind": "bullet"
    },
    {
     "at": "u2",
     "text": "Full → blocks steady DC",
     "kind": "good"
    }
   ],
   "from": "u1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Charge flows across the gap   ✓ onto one plate, off the other",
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
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 90,
      "text": "100 µF: 9 V → 18 V",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       20,
       150
      ],
      "w": 820,
      "h": 90,
      "text": "Q = C V → doubles (1800 µC)",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       280
      ],
      "w": 820,
      "h": 90,
      "text": "E = ½ C V² → × 4 (16.2 mJ)",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Same capacitor, 9 V → 18 V: charge? energy?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Q doubles: 1800 µC",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "E × 4 (V squared)",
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
     "text": "Plates + gap · Q = C V · E = ½ C V² · full → blocks DC",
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
