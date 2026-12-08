window.LESSON = {
 "title": "How Current Splits",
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
    "w": 900,
    "h": 540,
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
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        720,
        110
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
        720,
        470
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       420,
       110
      ],
      "b": [
       420,
       470
      ],
      "label": "3 Ω"
     },
     {
      "k": "R",
      "a": [
       720,
       110
      ],
      "b": [
       720,
       470
      ],
      "label": "6 Ω"
     },
     {
      "k": "dot",
      "at": [
       420,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       420,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ],
       [
        420,
        110
       ]
      ],
      "n": 8,
      "v": 75.0,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        420,
        470
       ]
      ],
      "n": 7,
      "v": 100,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        420,
        470
       ]
      ],
      "n": 12,
      "v": 50,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 6,
      "v": 75.0,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       530,
       380
      ],
      "fmt": "4 A",
      "a": 0,
      "dec": 1,
      "size": 32
     },
     {
      "k": "readout",
      "at": [
       830,
       380
      ],
      "fmt": "2 A",
      "a": 0,
      "dec": 1,
      "size": 32
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "At a fork, current splits unevenly",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "3 Ω || 6 Ω on 12 V → current in each?",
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
     "text": "Same voltage on each branch · Ohm's law · add the currents",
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
     "text": "Parallel: every branch gets the full voltage",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Smaller R → bigger current",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Split the current",
   "diagram": {
    "w": 900,
    "h": 540,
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
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        720,
        110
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
        720,
        470
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       420,
       110
      ],
      "b": [
       420,
       470
      ],
      "label": "3 Ω"
     },
     {
      "k": "R",
      "a": [
       720,
       110
      ],
      "b": [
       720,
       470
      ],
      "label": "6 Ω"
     },
     {
      "k": "dot",
      "at": [
       420,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       420,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ],
       [
        420,
        110
       ]
      ],
      "n": 8,
      "v": 75.0,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        420,
        470
       ]
      ],
      "n": 7,
      "v": 100,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        420,
        470
       ]
      ],
      "n": 12,
      "v": 50,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 6,
      "v": 75.0,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       530,
       380
      ],
      "fmt": "4 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 0
     },
     {
      "k": "readout",
      "at": [
       830,
       380
      ],
      "fmt": "2 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "12 ÷ 3 = 4 A",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "12 ÷ 6 = 2 A",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "Total: 4 + 2 = 6 A",
     "kind": "answer"
    },
    {
     "at": "s4",
     "text": "Shortcut: 6 × 6 ÷ 9 = 4 A",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Same push on both · the easier path passes more charge",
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
     "text": "✗ Bigger R gets more current   ✓ bigger R gets less",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 540,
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
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        720,
        110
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
        720,
        470
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       420,
       110
      ],
      "b": [
       420,
       470
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       720,
       110
      ],
      "b": [
       720,
       470
      ],
      "label": "4 Ω"
     },
     {
      "k": "dot",
      "at": [
       420,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       420,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "flow",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ],
       [
        420,
        110
       ]
      ],
      "n": 8,
      "v": 112.5,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        420,
        470
       ]
      ],
      "n": 7,
      "v": 150,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        420,
        470
       ]
      ],
      "n": 12,
      "v": 75,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "flow",
      "pts": [
       [
        420,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 6,
      "v": 112.5,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       530,
       380
      ],
      "fmt": "6 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 1
     },
     {
      "k": "readout",
      "at": [
       830,
       380
      ],
      "fmt": "3 A",
      "a": 0,
      "dec": 1,
      "size": 32,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "9 A into 2 Ω || 4 Ω → split?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "2 Ω: 6 A · 4 Ω: 3 A",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "Check: 6 × 2 = 12 V = 3 × 4",
     "kind": "good"
    }
   ],
   "from": "try"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "Same voltage · current splits opposite to R · branches add to the total",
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
