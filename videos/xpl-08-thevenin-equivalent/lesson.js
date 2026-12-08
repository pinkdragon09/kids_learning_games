window.LESSON = {
 "title": "Thevenin Equivalent, Step by Step",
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
      "k": "R",
      "a": [
       90,
       110
      ],
      "b": [
       400,
       110
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       400,
       110
      ],
      "b": [
       400,
       470
      ],
      "label": "12 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       90,
       470
      ],
      "b": [
       90,
       110
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ]
      ],
      "color": "#1a7f4b"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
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
        400,
        470
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       560,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        730,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       730,
       110
      ],
      "b": [
       730,
       470
      ],
      "label": "6 Ω load"
     },
     {
      "k": "wire",
      "pts": [
       [
        730,
        470
       ],
       [
        560,
        470
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Every new load means solving the whole circuit again… unless you shrink it",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "12 V · 4 Ω then 12 Ω · 6 Ω load across the 12 Ω → load current?",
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
     "text": "Remove the load → one battery + one resistor → put the load back → Ohm's law",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "bat",
      "a": [
       120,
       470
      ],
      "b": [
       120,
       110
      ],
      "label": "V_th"
     },
     {
      "k": "R",
      "a": [
       120,
       110
      ],
      "b": [
       480,
       110
      ],
      "label": "R_th"
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        470
       ],
       [
        480,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       480,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       480,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        680,
        110
       ]
      ],
      "show": 2
     },
     {
      "k": "R",
      "a": [
       680,
       110
      ],
      "b": [
       680,
       470
      ],
      "label": "load",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        680,
        470
       ],
       [
        480,
        470
       ]
      ],
      "show": 2
     },
     {
      "k": "label",
      "at": [
       300,
       550
      ],
      "s": "any battery + resistor circuit, seen from two terminals",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Any battery-resistor circuit ≈ V_th in series with R_th",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "V_th = terminal voltage with NO load",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "R_th = resistance between terminals, battery → wire",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Shrink it",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "R",
      "a": [
       90,
       110
      ],
      "b": [
       400,
       110
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       400,
       110
      ],
      "b": [
       400,
       470
      ],
      "label": "12 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       90,
       470
      ],
      "b": [
       90,
       110
      ],
      "label": "12 V",
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ]
      ],
      "color": "#1a7f4b",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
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
        400,
        470
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       560,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        730,
        110
       ]
      ],
      "hide": 0
     },
     {
      "k": "R",
      "a": [
       730,
       110
      ],
      "b": [
       730,
       470
      ],
      "label": "6 Ω load",
      "hide": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        730,
        470
       ],
       [
        560,
        470
       ]
      ],
      "hide": 0
     },
     {
      "k": "label",
      "at": [
       600,
       300
      ],
      "s": "V_th = 9 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 0,
      "hide": 1
     },
     {
      "k": "label",
      "at": [
       600,
       300
      ],
      "s": "R_th = 3 Ω",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "No load: V_th = 12 × 12 ÷ (4 + 12) = 9 V",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "Battery → wire: 4 Ω and 12 Ω in parallel"
    },
    {
     "at": "s3",
     "text": "R_th = 4 × 12 ÷ (4 + 12) = 3 Ω",
     "kind": "eq"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Put the load back",
   "diagram": {
    "w": 860,
    "h": 580,
    "parts": [
     {
      "k": "bat",
      "a": [
       120,
       470
      ],
      "b": [
       120,
       110
      ],
      "label": "9 V"
     },
     {
      "k": "R",
      "a": [
       120,
       110
      ],
      "b": [
       480,
       110
      ],
      "label": "3 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        680,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       680,
       110
      ],
      "b": [
       680,
       470
      ],
      "label": "6 Ω load"
     },
     {
      "k": "wire",
      "pts": [
       [
        680,
        470
       ],
       [
        120,
        470
       ]
      ]
     },
     {
      "k": "arrow",
      "a": [
       560,
       150
      ],
      "b": [
       640,
       150
      ],
      "color": "#b3402e",
      "label": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       600,
       200
      ],
      "s": "I = 1 A",
      "size": 36,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "s4",
     "text": "I = 9 V ÷ (3 + 6) Ω = 1 A",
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
     "text": "Any new load in one step: 3 Ω → 9 ÷ (3 + 3) = 1.5 A",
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
     "text": "✗ Keep the battery when finding R_th   ✓ replace it with a wire",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Include the load in R_th   ✓ load out first, back in at the end",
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
      "k": "R",
      "a": [
       90,
       110
      ],
      "b": [
       400,
       110
      ],
      "label": "10 Ω"
     },
     {
      "k": "R",
      "a": [
       400,
       110
      ],
      "b": [
       400,
       470
      ],
      "label": "10 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       90,
       470
      ],
      "b": [
       90,
       110
      ],
      "label": "20 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        470
       ],
       [
        90,
        110
       ]
      ],
      "color": "#1a7f4b"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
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
        400,
        470
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       560,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        730,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       730,
       110
      ],
      "b": [
       730,
       470
      ],
      "label": "5 Ω load"
     },
     {
      "k": "wire",
      "pts": [
       [
        730,
        470
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       600,
       520
      ],
      "s": "V_th = 10 V · R_th = 5 Ω",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       600,
       560
      ],
      "s": "I = 10 ÷ 10 = 1 A",
      "size": 30,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "20 V · 10 Ω then 10 Ω · 5 Ω load → load current?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "V_th = 10 V · R_th = 10 ∥ 10 = 5 Ω",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "I = 10 ÷ (5 + 5) = 1 A",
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
     "text": "No load → V_th · battery → wire → R_th · I = V_th ÷ (R_th + load)",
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
