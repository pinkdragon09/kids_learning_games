window.LESSON = {
 "title": "Ground and Node Voltages",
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
       80,
       100
      ],
      "b": [
       80,
       480
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        100
       ],
       [
        330,
        100
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       330,
       100
      ],
      "b": [
       330,
       200
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       200
      ],
      "b": [
       330,
       330
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       330
      ],
      "b": [
       330,
       480
      ],
      "label": "6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        80,
        480
       ],
       [
        80,
        100
       ],
       [
        330,
        100
       ],
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ],
      "n": 10,
      "v": 45,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 12
     },
     {
      "k": "ground",
      "at": [
       200,
       480
      ]
     },
     {
      "k": "dot",
      "at": [
       330,
       100
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       134
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       200
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       210
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       330
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       340
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       480
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       458
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "A voltmeter always compares two points",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Ground · node voltages · differences",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       80,
       100
      ],
      "b": [
       80,
       480
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        100
       ],
       [
        330,
        100
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       330,
       100
      ],
      "b": [
       330,
       200
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       200
      ],
      "b": [
       330,
       330
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       330
      ],
      "b": [
       330,
       480
      ],
      "label": "6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        80,
        480
       ],
       [
        80,
        100
       ],
       [
        330,
        100
       ],
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ],
      "n": 10,
      "v": 45,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 12
     },
     {
      "k": "ground",
      "at": [
       200,
       480
      ]
     },
     {
      "k": "dot",
      "at": [
       330,
       100
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       134
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       200
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       210
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       330
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       340
      ],
      "s": "",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       480
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       458
      ],
      "s": "0 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       600,
       470
      ],
      "s": "ground = 0 V (sea level)",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Ground = the zero you choose",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Node voltage = height · a reading = a difference",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "A voltage map",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       80,
       100
      ],
      "b": [
       80,
       480
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        100
       ],
       [
        330,
        100
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       330,
       100
      ],
      "b": [
       330,
       200
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       200
      ],
      "b": [
       330,
       330
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       330
      ],
      "b": [
       330,
       480
      ],
      "label": "6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        80,
        480
       ],
       [
        80,
        100
       ],
       [
        330,
        100
       ],
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ],
      "n": 10,
      "v": 45,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 12
     },
     {
      "k": "ground",
      "at": [
       200,
       480
      ]
     },
     {
      "k": "dot",
      "at": [
       330,
       100
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       134
      ],
      "s": "12 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right",
      "show": 1
     },
     {
      "k": "dot",
      "at": [
       330,
       200
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       210
      ],
      "s": "10 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right",
      "show": 1
     },
     {
      "k": "dot",
      "at": [
       330,
       330
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       340
      ],
      "s": "6 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right",
      "show": 1
     },
     {
      "k": "dot",
      "at": [
       330,
       480
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       458
      ],
      "s": "0 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        60
       ],
       [
        480,
        500
       ]
      ],
      "w": 3,
      "color": "#5f5a70",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        565,
        110
       ]
      ],
      "w": 8,
      "color": "#6b3fc4",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       522,
       96
      ],
      "s": "12 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        565,
        170
       ],
       [
        650,
        170
       ]
      ],
      "w": 8,
      "color": "#6b3fc4",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       607,
       156
      ],
      "s": "10 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        565,
        110
       ],
       [
        565,
        170
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ],
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        650,
        290
       ],
       [
        735,
        290
       ]
      ],
      "w": 8,
      "color": "#6b3fc4",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       692,
       276
      ],
      "s": "6 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        650,
        170
       ],
       [
        650,
        290
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ],
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        735,
        470
       ],
       [
        820,
        470
       ]
      ],
      "w": 8,
      "color": "#6b3fc4",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       777,
       456
      ],
      "s": "0 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        735,
        290
       ],
       [
        735,
        470
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ],
      "show": 2
     },
     {
      "k": "label",
      "at": [
       559,
       148.0
      ],
      "s": "−2 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       644,
       238.0
      ],
      "s": "−4 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       729,
       388.0
      ],
      "s": "−6 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       650,
       525
      ],
      "s": "voltage map",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "12 V · 2 Ω + 4 Ω + 6 Ω = 12 Ω",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "I = 12 ÷ 12 = 1 A everywhere",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "Nodes: 12, 10, 6, 0 V",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "Drops 2 + 4 + 6 = 12 V",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Move the ground",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       80,
       100
      ],
      "b": [
       80,
       480
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        100
       ],
       [
        330,
        100
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       330,
       100
      ],
      "b": [
       330,
       200
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       200
      ],
      "b": [
       330,
       330
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       330
      ],
      "b": [
       330,
       480
      ],
      "label": "6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        80,
        480
       ],
       [
        80,
        100
       ],
       [
        330,
        100
       ],
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ],
      "n": 10,
      "v": 45,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 12
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        200
       ],
       [
        440,
        200
       ]
      ]
     },
     {
      "k": "ground",
      "at": [
       440,
       200
      ]
     },
     {
      "k": "dot",
      "at": [
       330,
       100
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       134
      ],
      "s": "+2 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       200
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       210
      ],
      "s": "0 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       330
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       340
      ],
      "s": "−4 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       480
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       458
      ],
      "s": "−10 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        60
       ],
       [
        480,
        500
       ]
      ],
      "w": 3,
      "color": "#5f5a70"
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        565,
        110
       ]
      ],
      "w": 8,
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       522,
       96
      ],
      "s": "2 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        565,
        170
       ],
       [
        650,
        170
       ]
      ],
      "w": 8,
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       607,
       156
      ],
      "s": "0 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        565,
        110
       ],
       [
        565,
        170
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        650,
        290
       ],
       [
        735,
        290
       ]
      ],
      "w": 8,
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       692,
       276
      ],
      "s": "-4 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        650,
        170
       ],
       [
        650,
        290
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        735,
        470
       ],
       [
        820,
        470
       ]
      ],
      "w": 8,
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       777,
       456
      ],
      "s": "-10 V",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        735,
        290
       ],
       [
        735,
        470
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       8,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       559,
       148.0
      ],
      "s": "−2 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       644,
       238.0
      ],
      "s": "−4 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       729,
       388.0
      ],
      "s": "−6 V",
      "size": 24,
      "color": "#b3402e",
      "align": "right",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       650,
       525
      ],
      "s": "voltage map",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "g1",
     "text": "Ground at node 2: +2, 0, −4, −10 V",
     "kind": "bullet"
    },
    {
     "at": "g2",
     "text": "Differences unchanged: the staircase just slides",
     "kind": "good"
    }
   ],
   "from": "g1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Negative node = broken   ✓ just below your chosen ground",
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
    "h": 560,
    "parts": [
     {
      "k": "bat",
      "a": [
       80,
       100
      ],
      "b": [
       80,
       480
      ],
      "label": "12 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        100
       ],
       [
        330,
        100
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       330,
       100
      ],
      "b": [
       330,
       200
      ],
      "label": "2 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       200
      ],
      "b": [
       330,
       330
      ],
      "label": "4 Ω"
     },
     {
      "k": "R",
      "a": [
       330,
       330
      ],
      "b": [
       330,
       480
      ],
      "label": "6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        80,
        480
       ],
       [
        80,
        100
       ],
       [
        330,
        100
       ],
       [
        330,
        480
       ],
       [
        80,
        480
       ]
      ],
      "n": 10,
      "v": 45,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 12
     },
     {
      "k": "ground",
      "at": [
       200,
       480
      ]
     },
     {
      "k": "dot",
      "at": [
       330,
       100
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       134
      ],
      "s": "12 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       200
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       210
      ],
      "s": "10 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       330
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       340
      ],
      "s": "6 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "dot",
      "at": [
       330,
       480
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       305,
       458
      ],
      "s": "0 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "right"
     },
     {
      "k": "meter",
      "at": [
       600,
       330
      ],
      "letter": "V"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        200
       ],
       [
        600,
        200
       ],
       [
        600,
        294
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        480
       ],
       [
        600,
        480
       ],
       [
        600,
        366
       ]
      ]
     },
     {
      "k": "readout",
      "at": [
       740,
       330
      ],
      "fmt": "? V",
      "a": 0,
      "dec": 1,
      "size": 34,
      "hide": 1
     },
     {
      "k": "readout",
      "at": [
       740,
       330
      ],
      "fmt": "10 V",
      "a": 0,
      "dec": 1,
      "size": 34,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Voltmeter between the 10 V node and 0 V → reading?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "10 V: the difference in heights",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "4 V + 6 V = 10 V across both resistors",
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
     "text": "Ground = 0 · node voltage = height · readings are differences · moving ground changes nothing real",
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
