window.LESSON = {
 "title": "A Pyramid of Resistors: Solve It With Symmetry",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 20  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 20",
   "diagram": {
    "w": 640,
    "h": 600,
    "parts": [
     {
      "k": "R",
      "id": "AC",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BC",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "AD",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BD",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "CD",
      "a": [
       320,
       60
      ],
      "b": [
       320,
       500
      ],
      "label": "",
      "labelOff": [
       36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        280
       ],
       [
        100,
        570
       ],
       [
        220,
        570
       ]
      ]
     },
     {
      "k": "R",
      "id": "AB",
      "a": [
       220,
       570
      ],
      "b": [
       420,
       570
      ],
      "label": "12 Ω",
      "labelOff": [
       0,
       48
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        570
       ],
       [
        540,
        570
       ],
       [
        540,
        280
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       62,
       280
      ],
      "s": "A",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       580,
       280
      ],
      "s": "B",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       320,
       18
      ],
      "s": "C",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       372,
       486
      ],
      "s": "D",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       90
      ],
      "s": "12 Ω on every edge",
      "size": 28,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       100,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       540,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       500
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "No series, no parallel… use SYMMETRY",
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
     "text": "Mirror-image points → same voltage",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "Same voltage at both ends → no current → delete the resistor",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Find R_AB and I_BC (24 V across A–B)",
   "diagram": {
    "w": 640,
    "h": 600,
    "parts": [
     {
      "k": "R",
      "id": "AC",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BC",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "AD",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BD",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "CD",
      "a": [
       320,
       60
      ],
      "b": [
       320,
       500
      ],
      "label": "",
      "labelOff": [
       36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        280
       ],
       [
        100,
        570
       ],
       [
        220,
        570
       ]
      ]
     },
     {
      "k": "R",
      "id": "AB",
      "a": [
       220,
       570
      ],
      "b": [
       420,
       570
      ],
      "label": "12 Ω",
      "labelOff": [
       0,
       48
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        570
       ],
       [
        540,
        570
       ],
       [
        540,
        280
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       62,
       280
      ],
      "s": "A",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       580,
       280
      ],
      "s": "B",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       320,
       18
      ],
      "s": "C",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       372,
       486
      ],
      "s": "D",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       90
      ],
      "s": "12 Ω on every edge",
      "size": 28,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       100,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       540,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       500
      ]
     }
    ]
   },
   "items": [
    {
     "at": "plan",
     "text": "Plan: spot symmetry → delete → simplify",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "C and D are mirror images (12 Ω to A, 12 Ω to B)",
     "hi": [
      "AC",
      "BC",
      "AD",
      "BD"
     ]
    },
    {
     "at": "s2",
     "text": "V_C = V_D = 12 V → I_CD = 0, delete CD",
     "hi": [
      "CD"
     ]
    }
   ],
   "from": "q"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Flatten it: three paths",
   "diagram": {
    "w": 760,
    "h": 420,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        80,
        360
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        680,
        60
       ],
       [
        680,
        360
       ]
      ]
     },
     {
      "k": "R",
      "id": "p1",
      "a": [
       80,
       60
      ],
      "b": [
       680,
       60
      ],
      "label": "12 Ω  (A→B)"
     },
     {
      "k": "R",
      "id": "p2a",
      "a": [
       80,
       210
      ],
      "b": [
       380,
       210
      ],
      "label": "12"
     },
     {
      "k": "R",
      "id": "p2b",
      "a": [
       380,
       210
      ],
      "b": [
       680,
       210
      ],
      "label": "12"
     },
     {
      "k": "R",
      "id": "p3a",
      "a": [
       80,
       360
      ],
      "b": [
       380,
       360
      ],
      "label": "12"
     },
     {
      "k": "R",
      "id": "p3b",
      "a": [
       380,
       360
      ],
      "b": [
       680,
       360
      ],
      "label": "12"
     },
     {
      "k": "label",
      "at": [
       380,
       250
      ],
      "s": "C",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       380,
       400
      ],
      "s": "D",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       40,
       210
      ],
      "s": "A",
      "size": 40,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       720,
       210
      ],
      "s": "B",
      "size": 40,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "dot",
      "at": [
       380,
       210
      ]
     },
     {
      "k": "dot",
      "at": [
       380,
       360
      ]
     },
     {
      "k": "dot",
      "at": [
       80,
       210
      ]
     },
     {
      "k": "dot",
      "at": [
       680,
       210
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "Paths: 12 Ω, 24 Ω (via C), 24 Ω (via D)",
     "hi": [
      "p1"
     ]
    },
    {
     "at": "s4",
     "text": "1/R = 1/12 + 1/24 + 1/24 = 1/6 → R_AB = 6 Ω"
    },
    {
     "at": "s5",
     "text": "Direct: 24 V ÷ 12 Ω = 2 A",
     "hi": [
      "p1"
     ],
     "notes": [
      [
       380,
       110,
       "2 A"
      ]
     ]
    },
    {
     "at": "s6",
     "text": "Via C: 24 V ÷ 24 Ω = 1 A = I_BC",
     "hi": [
      "p2a",
      "p2b"
     ],
     "notes": [
      [
       230,
       260,
       "1 A"
      ]
     ]
    },
    {
     "at": "s7",
     "text": "Check: 2 + 1 + 1 = 4 A = 24 ÷ 6 ✓",
     "kind": "good"
    }
   ],
   "from": "s3"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "Current needs a voltage DIFFERENCE: 0 V across CD → 0 A",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "Symmetry → three simple parallel paths",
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
     "text": "✗ Hunting for series/parallel pairs in the pyramid: there are none",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Forgetting the direct A–B path",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "diagram": {
    "w": 640,
    "h": 600,
    "parts": [
     {
      "k": "R",
      "id": "AC",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BC",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       60
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "AD",
      "a": [
       100,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "BD",
      "a": [
       540,
       280
      ],
      "b": [
       320,
       500
      ],
      "label": ""
     },
     {
      "k": "R",
      "id": "CD",
      "a": [
       320,
       60
      ],
      "b": [
       320,
       500
      ],
      "label": "",
      "labelOff": [
       36,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        280
       ],
       [
        100,
        570
       ],
       [
        220,
        570
       ]
      ]
     },
     {
      "k": "R",
      "id": "AB",
      "a": [
       220,
       570
      ],
      "b": [
       420,
       570
      ],
      "label": "12 Ω",
      "labelOff": [
       0,
       48
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        420,
        570
       ],
       [
        540,
        570
       ],
       [
        540,
        280
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       62,
       280
      ],
      "s": "A",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       580,
       280
      ],
      "s": "B",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       320,
       18
      ],
      "s": "C",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       372,
       486
      ],
      "s": "D",
      "size": 44,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       560,
       90
      ],
      "s": "12 Ω on every edge",
      "size": 28,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       100,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       540,
       280
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       320,
       500
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "10 Ω edges, 30 V across A–B. R_AB? I_AC?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "10 || 20 || 20 = 5 Ω"
    },
    {
     "at": "ans2",
     "text": "R_AB = 5 Ω,  I_AC = 30 ÷ 20 = 1.5 A",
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
     "text": "Mirror-image points · same voltage · no current · delete and simplify",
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
