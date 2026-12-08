window.LESSON = {
 "title": "Potentiometers and Rheostats",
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
    "h": 540,
    "parts": [
     {
      "k": "circle",
      "at": [
       560,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false
     },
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
        180,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       180,
       110
      ],
      "b": [
       380,
       110
      ],
      "label": "rheostat"
     },
     {
      "k": "arrow",
      "a": [
       330,
       40
      ],
      "b": [
       250,
       100
      ],
      "color": "#6b3fc4",
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        380,
        110
       ],
       [
        510,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       510,
       110
      ],
      "b": [
       610,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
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
        90,
        470
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       560,
       190
      ],
      "s": "6 Ω bulb",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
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
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 80,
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
     "text": "Knobs and sliders: a resistor with a sliding contact",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Potentiometers · rheostats · dimmers",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "head": "Potentiometer",
   "diagram": {
    "w": 860,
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
        400,
        110
       ],
       [
        400,
        140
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
        400,
        470
       ],
       [
        400,
        440
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       370,
       140
      ],
      "w": 60,
      "h": 300,
      "text": null,
      "fill": "#f3dfb6",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       470,
       120
      ],
      "s": "10 kΩ",
      "size": 28,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       560,
       350.0
      ],
      "b": [
       440,
       350.0
      ],
      "color": "#6b3fc4",
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        350.0
       ],
       [
        650,
        350.0
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       650,
       350.0
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       470,
       324.0
      ],
      "s": "wiper at 30%",
      "size": 24,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        650,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       650,
       470
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       670,
       480
      ],
      "s": "0 V",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Long resistor + sliding wiper",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Battery across the ends → an adjustable divider",
     "kind": "good"
    },
    {
     "at": "k3",
     "text": "One end + wiper = rheostat (variable resistor)",
     "kind": "note"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "Pick off a voltage",
   "diagram": {
    "w": 860,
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
        400,
        110
       ],
       [
        400,
        140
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
        400,
        470
       ],
       [
        400,
        440
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       370,
       140
      ],
      "w": 60,
      "h": 300,
      "text": null,
      "fill": "#f3dfb6",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       470,
       120
      ],
      "s": "10 kΩ",
      "size": 28,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       560,
       350.0
      ],
      "b": [
       440,
       350.0
      ],
      "color": "#6b3fc4",
      "label": null,
      "hide": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        350.0
       ],
       [
        650,
        350.0
       ]
      ],
      "hide": 2
     },
     {
      "k": "dot",
      "at": [
       650,
       350.0
      ],
      "r": 11,
      "color": "#2a2440",
      "hide": 2
     },
     {
      "k": "label",
      "at": [
       470,
       324.0
      ],
      "s": "wiper at 30%",
      "size": 24,
      "color": "#6b3fc4",
      "align": "left",
      "hide": 2
     },
     {
      "k": "arrow",
      "a": [
       560,
       260.0
      ],
      "b": [
       440,
       260.0
      ],
      "color": "#6b3fc4",
      "label": null,
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        260.0
       ],
       [
        650,
        260.0
       ]
      ],
      "show": 2
     },
     {
      "k": "dot",
      "at": [
       650,
       260.0
      ],
      "r": 11,
      "color": "#2a2440",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       470,
       234.0
      ],
      "s": "wiper at 60%",
      "size": 24,
      "color": "#6b3fc4",
      "align": "left",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        650,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       650,
       470
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       670,
       480
      ],
      "s": "0 V",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "readout",
      "at": [
       770,
       300
      ],
      "fmt": "out: 2.7 V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "hide": 2
     },
     {
      "k": "readout",
      "at": [
       770,
       300
      ],
      "fmt": "out: 5.4 V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "9 V across 10 kΩ · wiper at 30%",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "30% × 9 V = 2.7 V",
     "kind": "answer"
    },
    {
     "at": "s3",
     "text": "60% → 5.4 V",
     "kind": "eq"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "A dimmer",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "circle",
      "at": [
       560,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "hide": 1
     },
     {
      "k": "circle",
      "at": [
       560,
       110
      ],
      "r": 40,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 1
     },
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
        180,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       180,
       110
      ],
      "b": [
       380,
       110
      ],
      "label": "rheostat"
     },
     {
      "k": "arrow",
      "a": [
       330,
       40
      ],
      "b": [
       250,
       100
      ],
      "color": "#6b3fc4",
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        380,
        110
       ],
       [
        510,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       510,
       110
      ],
      "b": [
       610,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        610,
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
        90,
        470
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       560,
       190
      ],
      "s": "6 Ω bulb",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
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
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 80,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "hide": 1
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
        790,
        110
       ],
       [
        790,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 40,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "show": 1
     },
     {
      "k": "readout",
      "at": [
       450,
       320
      ],
      "fmt": "rheostat 0 Ω: 2 A · 24 W",
      "a": 0,
      "dec": 1,
      "size": 30,
      "hide": 1
     },
     {
      "k": "readout",
      "at": [
       450,
       320
      ],
      "fmt": "rheostat 6 Ω: 1 A · 6 W",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "d1",
     "text": "0 Ω: 12 ÷ 6 = 2 A · 24 W",
     "kind": "eq"
    },
    {
     "at": "d2",
     "text": "6 Ω: 12 ÷ 12 = 1 A · 6 W (a quarter)",
     "kind": "answer"
    }
   ],
   "from": "d1"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why",
     "text": "Knobs, controllers, dimmers: position → voltage",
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
     "text": "✗ Half the current = half the power   ✓ a quarter (I²)",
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
        400,
        110
       ],
       [
        400,
        140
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
        400,
        470
       ],
       [
        400,
        440
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       370,
       140
      ],
      "w": 60,
      "h": 300,
      "text": null,
      "fill": "#f3dfb6",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       470,
       120
      ],
      "s": "10 kΩ",
      "size": 28,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       560,
       215.0
      ],
      "b": [
       440,
       215.0
      ],
      "color": "#6b3fc4",
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        215.0
       ],
       [
        650,
        215.0
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       650,
       215.0
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       470,
       189.0
      ],
      "s": "wiper at 75%",
      "size": 24,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        470
       ],
       [
        650,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       650,
       470
      ],
      "r": 11,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       670,
       480
      ],
      "s": "0 V",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "readout",
      "at": [
       770,
       300
      ],
      "fmt": "out: ? V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "hide": 1
     },
     {
      "k": "readout",
      "at": [
       770,
       300
      ],
      "fmt": "out: 6.75 V",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Wiper at 75% of 9 V → output?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "0.75 × 9 = 6.75 V",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "Top: 9 V · bottom: 0 V",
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
     "text": "Potentiometer = adjustable divider · rheostat = adjustable resistor",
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
