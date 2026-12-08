window.LESSON = {
 "title": "Internal Resistance",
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
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       40,
       80
      ],
      "w": 250,
      "h": 420,
      "text": null,
      "fill": "#eef0f7",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       165,
       60
      ],
      "s": "real battery",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "bat",
      "a": [
       120,
       140
      ],
      "b": [
       120,
       300
      ],
      "label": "9 V"
     },
     {
      "k": "R",
      "a": [
       120,
       300
      ],
      "b": [
       120,
       460
      ],
      "label": "r = 1 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        140
       ],
       [
        120,
        110
       ],
       [
        430,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       430,
       110
      ],
      "b": [
       700,
       110
      ],
      "label": "8 Ω load"
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        110
       ],
       [
        700,
        110
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ],
       [
        120,
        460
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       290,
       110
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       290,
       470
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 50,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 200,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Car starts → headlights dim. Why?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "9 V, r = 1 Ω, 8 Ω load → current? load voltage?",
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
     "text": "Battery = perfect source + small inside resistor · then series",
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
     "text": "Every real battery has internal resistance r",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "EMF = the voltage the chemicals make",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Terminal voltage = EMF − I × r",
     "kind": "eq"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "A two-resistor series circuit",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       40,
       80
      ],
      "w": 250,
      "h": 420,
      "text": null,
      "fill": "#eef0f7",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       165,
       60
      ],
      "s": "real battery",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "bat",
      "a": [
       120,
       140
      ],
      "b": [
       120,
       300
      ],
      "label": "9 V"
     },
     {
      "k": "R",
      "a": [
       120,
       300
      ],
      "b": [
       120,
       460
      ],
      "label": "r = 1 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        140
       ],
       [
        120,
        110
       ],
       [
        430,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       430,
       110
      ],
      "b": [
       700,
       110
      ],
      "label": "8 Ω load",
      "hide": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        110
       ],
       [
        700,
        110
       ]
      ],
      "color": "#b3402e",
      "show": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ],
       [
        120,
        460
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       290,
       110
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       290,
       470
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 50,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "hide": 3
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 200,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "show": 3
     },
     {
      "k": "readout",
      "at": [
       550,
       300
      ],
      "fmt": "1.0 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 0,
      "hide": 3
     },
     {
      "k": "readout",
      "at": [
       550,
       400
      ],
      "fmt": "terminal: 8.0 V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 2,
      "hide": 3
     },
     {
      "k": "readout",
      "at": [
       550,
       300
      ],
      "fmt": "9.0 A: hot!",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 3,
      "color": "#ffb3a0"
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "9 V ÷ (8 + 1) Ω = 1 A",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "Inside: 1 A × 1 Ω = 1 V lost",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "Load: 9 − 1 = 8 V ✓",
     "kind": "answer"
    },
    {
     "at": "s4",
     "text": "Short: 9 ÷ 1 = 9 A → hot!",
     "kind": "warn"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "More current → more voltage lost inside",
     "kind": "good"
    },
    {
     "at": "why2",
     "text": "Loaded battery reads below its label",
     "kind": "note"
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Always the label voltage   ✓ only with almost no current",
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
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       40,
       80
      ],
      "w": 250,
      "h": 420,
      "text": null,
      "fill": "#eef0f7",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       165,
       60
      ],
      "s": "real battery",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "bat",
      "a": [
       120,
       140
      ],
      "b": [
       120,
       300
      ],
      "label": "1.5 V"
     },
     {
      "k": "R",
      "a": [
       120,
       300
      ],
      "b": [
       120,
       460
      ],
      "label": "r = 0.5 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        140
       ],
       [
        120,
        110
       ],
       [
        430,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       430,
       110
      ],
      "b": [
       700,
       110
      ],
      "label": "2.5 Ω load"
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        110
       ],
       [
        700,
        110
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ],
       [
        120,
        460
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       290,
       110
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       290,
       470
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 50,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        120,
        470
       ],
       [
        120,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        120,
        470
       ]
      ],
      "n": 18,
      "v": 200,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       550,
       300
      ],
      "fmt": "0.50 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 1
     },
     {
      "k": "readout",
      "at": [
       550,
       400
      ],
      "fmt": "terminal: 1.25 V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "1.5 V, r = 0.5 Ω, 2.5 Ω bulb → I? terminal V?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "1.5 ÷ 3 = 0.5 A",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "0.5 × 2.5 = 1.25 V",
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
     "text": "Real battery = source + inside r · terminal V = EMF − I r",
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
