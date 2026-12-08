window.LESSON = {
 "title": "Reading Circuit Diagrams",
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
       290,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       520,
       345
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       720,
       290
      ],
      "r": 50,
      "fill": "#ffe680",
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
      "label": "6 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        240,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       240,
       110
      ],
      "b": [
       340,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        250
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       720,
       250
      ],
      "b": [
       720,
       330
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        330
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        520,
        170
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       520,
       170
      ],
      "b": [
       520,
       250
      ],
      "label": null,
      "open": false
     },
     {
      "k": "sw",
      "a": [
       520,
       170
      ],
      "b": [
       520,
       250
      ],
      "label": null,
      "open": true
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        250
       ],
       [
        520,
        300
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       520,
       300
      ],
      "b": [
       520,
       390
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        390
       ],
       [
        520,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       520,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       520,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       290,
       60
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       470,
       345
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       770,
       290
      ],
      "s": "C",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left"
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
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 60,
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
        520,
        110
       ],
       [
        520,
        470
       ]
      ],
      "n": 5,
      "v": 60,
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
     "text": "A circuit diagram is a map of the current",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Symbols · junction dots · tracing a path",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "head": "The symbols",
   "diagram": {
    "w": 860,
    "h": 460,
    "parts": [
     {
      "k": "bat",
      "a": [
       50,
       100
      ],
      "b": [
       170,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       110,
       175
      ],
      "s": "battery",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       110,
       40
      ],
      "s": "+ is the long line",
      "size": 22,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "R",
      "a": [
       250,
       100
      ],
      "b": [
       390,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       320,
       175
      ],
      "s": "resistor",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "bulb",
      "a": [
       470,
       100
      ],
      "b": [
       590,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       530,
       175
      ],
      "s": "bulb",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "sw",
      "a": [
       680,
       100
      ],
      "b": [
       800,
       100
      ],
      "label": null,
      "open": true
     },
     {
      "k": "label",
      "at": [
       740,
       175
      ],
      "s": "switch (open)",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Battery: long line = +",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Resistor · bulb · switch · ammeter A · voltmeter V · ground",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Meters and ground",
   "diagram": {
    "w": 860,
    "h": 460,
    "parts": [
     {
      "k": "bat",
      "a": [
       50,
       100
      ],
      "b": [
       170,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       110,
       175
      ],
      "s": "battery",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       110,
       40
      ],
      "s": "+ is the long line",
      "size": 22,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "R",
      "a": [
       250,
       100
      ],
      "b": [
       390,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       320,
       175
      ],
      "s": "resistor",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "bulb",
      "a": [
       470,
       100
      ],
      "b": [
       590,
       100
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       530,
       175
      ],
      "s": "bulb",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "sw",
      "a": [
       680,
       100
      ],
      "b": [
       800,
       100
      ],
      "label": null,
      "open": true
     },
     {
      "k": "label",
      "at": [
       740,
       175
      ],
      "s": "switch (open)",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "meter",
      "at": [
       110,
       330
      ],
      "letter": "A"
     },
     {
      "k": "label",
      "at": [
       110,
       410
      ],
      "s": "ammeter",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "meter",
      "at": [
       320,
       330
      ],
      "letter": "V"
     },
     {
      "k": "label",
      "at": [
       320,
       410
      ],
      "s": "voltmeter",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "ground",
      "at": [
       530,
       290
      ]
     },
     {
      "k": "label",
      "at": [
       530,
       410
      ],
      "s": "ground",
      "size": 28,
      "color": "#2a2440",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "Meters: a circle with a letter",
     "kind": "bullet"
    },
    {
     "at": "k4",
     "text": "Dot = joined · no dot = not joined",
     "kind": "good"
    }
   ],
   "from": "k3"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "Open the branch switch",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "circle",
      "at": [
       290,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       520,
       345
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 2
     },
     {
      "k": "circle",
      "at": [
       720,
       290
      ],
      "r": 50,
      "fill": "#ffe680",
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
      "label": "6 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        240,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       240,
       110
      ],
      "b": [
       340,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        250
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       720,
       250
      ],
      "b": [
       720,
       330
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        330
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        520,
        170
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       520,
       170
      ],
      "b": [
       520,
       250
      ],
      "label": null,
      "hide": 2,
      "open": false
     },
     {
      "k": "sw",
      "a": [
       520,
       170
      ],
      "b": [
       520,
       250
      ],
      "label": null,
      "show": 2,
      "open": true
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        250
       ],
       [
        520,
        300
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       520,
       300
      ],
      "b": [
       520,
       390
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        390
       ],
       [
        520,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       520,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       520,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       290,
       60
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       470,
       345
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       770,
       290
      ],
      "s": "C",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left"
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
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 60,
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
        520,
        110
       ],
       [
        520,
        470
       ]
      ],
      "n": 5,
      "v": 60,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "hide": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "A in the main line · B and C in branches",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "Trace: + → A → split → rejoin → −",
     "kind": "bullet"
    },
    {
     "at": "s3",
     "text": "Open B's switch → B off · A and C stay lit",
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
     "text": "A bulb lights only on a complete, closed loop",
     "kind": "good"
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        200
       ],
       [
        360,
        200
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        60
       ],
       [
        220,
        340
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       220,
       200
      ],
      "r": 14,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       220,
       390
      ],
      "s": "dot: joined",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        200
       ],
       [
        780,
        200
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        60
       ],
       [
        640,
        340
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       640,
       390
      ],
      "s": "no dot: not joined",
      "size": 32,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "m1",
     "text": "✗ Crossing wires are joined   ✓ only with a dot",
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
      "k": "circle",
      "at": [
       290,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 1
     },
     {
      "k": "circle",
      "at": [
       520,
       345
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 1
     },
     {
      "k": "circle",
      "at": [
       720,
       290
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 1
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
      "label": "6 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        110
       ],
       [
        120,
        110
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       120,
       110
      ],
      "b": [
       200,
       110
      ],
      "label": null,
      "hide": 1,
      "open": false
     },
     {
      "k": "sw",
      "a": [
       120,
       110
      ],
      "b": [
       200,
       110
      ],
      "label": null,
      "show": 1,
      "open": true
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        110
       ],
       [
        240,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       240,
       110
      ],
      "b": [
       340,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        250
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       720,
       250
      ],
      "b": [
       720,
       330
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        330
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        110
       ],
       [
        520,
        170
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        170
       ],
       [
        520,
        250
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        250
       ],
       [
        520,
        300
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       520,
       300
      ],
      "b": [
       520,
       390
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        390
       ],
       [
        520,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       520,
       110
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       520,
       470
      ],
      "r": 12,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       290,
       60
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       470,
       345
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       770,
       290
      ],
      "s": "C",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left"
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
        720,
        110
       ],
       [
        720,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 18,
      "v": 60,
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
        520,
        110
       ],
       [
        520,
        470
       ]
      ],
      "n": 5,
      "v": 60,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "hide": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Switch in the main line, opened → which bulbs stay lit?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "None: every loop is broken",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "Main switch controls all · branch switch controls its branch",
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
     "text": "Learn the symbols · dot = joined · a bulb lights only on a closed loop",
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
