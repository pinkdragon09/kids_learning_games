window.LESSON = {
 "title": "Switches as Logic",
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
      "k": "bat",
      "a": [
       90,
       300
      ],
      "b": [
       90,
       480
      ],
      "label": "6 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        300
       ],
       [
        220,
        300
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        480
       ],
       [
        380,
        480
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       380,
       480
      ],
      "b": [
       480,
       480
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        480
       ],
       [
        780,
        480
       ],
       [
        780,
        300
       ],
       [
        640,
        300
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        220
       ],
       [
        560,
        220
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        380
       ],
       [
        560,
        380
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       220,
       300
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       300,
       220
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       300,
       380
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       640,
       300
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       220
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       380
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       170,
       170
      ],
      "s": "switch 1",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       690,
       170
      ],
      "s": "switch 2",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       430,
       300
      ],
      "s": "two traveler wires",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       430,
       480
      ],
      "r": 46,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        300
       ],
       [
        300,
        220
       ]
      ],
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        300
       ],
       [
        560,
        220
       ]
      ],
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        300
       ],
       [
        300,
        220
       ]
      ],
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        300
       ],
       [
        560,
        380
       ]
      ],
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Plain switches can do logic",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "A light switched from the bottom AND the top of the stairs?",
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
     "text": "Try series, then parallel · truth table for each",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Series = AND",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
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
      "show": 0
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
        180,
        110
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       180,
       110
      ],
      "b": [
       280,
       110
      ],
      "label": null,
      "hide": 0,
      "open": true
     },
     {
      "k": "sw",
      "a": [
       180,
       110
      ],
      "b": [
       280,
       110
      ],
      "label": null,
      "show": 0,
      "open": false
     },
     {
      "k": "wire",
      "pts": [
       [
        280,
        110
       ],
       [
        360,
        110
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       360,
       110
      ],
      "b": [
       460,
       110
      ],
      "label": null,
      "hide": 0,
      "open": true
     },
     {
      "k": "sw",
      "a": [
       360,
       110
      ],
      "b": [
       460,
       110
      ],
      "label": null,
      "show": 0,
      "open": false
     },
     {
      "k": "wire",
      "pts": [
       [
        460,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        240
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       230,
       60
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       410,
       60
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "bulb",
      "a": [
       720,
       240
      ],
      "b": [
       720,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        340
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
      "k": "table",
      "at": [
       280,
       250
      ],
      "rows": [
       [
        "A",
        "B",
        "light"
       ],
       [
        0,
        0,
        0
       ],
       [
        0,
        1,
        0
       ],
       [
        1,
        0,
        0
       ],
       [
        1,
        1,
        1
       ]
      ],
      "cw": 80,
      "ch": 36,
      "head": true,
      "size": 24
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Series: both closed → light (AND)",
     "kind": "bullet"
    },
    {
     "at": "s1",
     "text": "One open → the other can't help",
     "kind": "warn"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Parallel = OR",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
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
      "show": 0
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
        300,
        110
       ],
       [
        300,
        150
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        150
       ],
       [
        220,
        150
       ],
       [
        220,
        200
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        150
       ],
       [
        380,
        150
       ],
       [
        380,
        200
       ]
      ]
     },
     {
      "k": "sw",
      "a": [
       220,
       200
      ],
      "b": [
       220,
       290
      ],
      "label": null,
      "hide": 0,
      "open": true
     },
     {
      "k": "sw",
      "a": [
       220,
       200
      ],
      "b": [
       220,
       290
      ],
      "label": null,
      "show": 0,
      "open": false
     },
     {
      "k": "sw",
      "a": [
       380,
       200
      ],
      "b": [
       380,
       290
      ],
      "label": null,
      "open": true
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        290
       ],
       [
        220,
        340
       ],
       [
        380,
        340
       ],
       [
        380,
        290
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        340
       ],
       [
        300,
        380
       ],
       [
        500,
        380
       ],
       [
        500,
        110
       ],
       [
        720,
        110
       ],
       [
        720,
        240
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       170,
       245
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       430,
       245
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "bulb",
      "a": [
       720,
       240
      ],
      "b": [
       720,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        720,
        340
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
      "k": "table",
      "at": [
       526,
       122
      ],
      "rows": [
       [
        "A",
        "B",
        "light"
       ],
       [
        0,
        0,
        0
       ],
       [
        0,
        1,
        1
       ],
       [
        1,
        0,
        1
       ],
       [
        1,
        1,
        1
       ]
      ],
      "cw": 52,
      "ch": 30,
      "head": true,
      "size": 20
     }
    ]
   },
   "items": [
    {
     "at": "k2",
     "text": "Parallel: either closed → light (OR)",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "One closed → the other can't turn it off",
     "kind": "warn"
    }
   ],
   "from": "k2"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The 3-way staircase light",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "bat",
      "a": [
       90,
       300
      ],
      "b": [
       90,
       480
      ],
      "label": "6 V"
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        300
       ],
       [
        220,
        300
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        90,
        480
       ],
       [
        380,
        480
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       380,
       480
      ],
      "b": [
       480,
       480
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        480
       ],
       [
        780,
        480
       ],
       [
        780,
        300
       ],
       [
        640,
        300
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        220
       ],
       [
        560,
        220
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        380
       ],
       [
        560,
        380
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       220,
       300
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       300,
       220
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       300,
       380
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       640,
       300
      ],
      "r": 10,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       220
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       560,
       380
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       170,
       170
      ],
      "s": "switch 1",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       690,
       170
      ],
      "s": "switch 2",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       430,
       300
      ],
      "s": "two traveler wires",
      "size": 24,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       430,
       480
      ],
      "r": 46,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        300
       ],
       [
        300,
        220
       ]
      ],
      "hide": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        300
       ],
       [
        560,
        220
       ]
      ],
      "hide": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        220,
        300
       ],
       [
        300,
        220
       ]
      ],
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        640,
        300
       ],
       [
        560,
        380
       ]
      ],
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "Two SPDT switches: middle → either wire",
     "kind": "bullet"
    },
    {
     "at": "s4",
     "text": "Two traveler wires · same wire → light on",
     "kind": "bullet"
    },
    {
     "at": "s5",
     "text": "Flip either switch → the light toggles",
     "kind": "answer"
    }
   ],
   "from": "s3"
  },
  {
   "section": "WHY IT WORKS",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       40,
       60
      ],
      "w": 330,
      "h": 300,
      "text": null,
      "fill": "#d4e1fa",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       205,
       90
      ],
      "s": "small current",
      "size": 28,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       205,
       210
      ],
      "s": "coil",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       490,
       60
      ],
      "w": 330,
      "h": 300,
      "text": null,
      "fill": "#fbd7a8",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       655,
       90
      ],
      "s": "big current",
      "size": 28,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "sw",
      "a": [
       590,
       230
      ],
      "b": [
       720,
       230
      ],
      "label": null,
      "hide": 1,
      "open": true
     },
     {
      "k": "sw",
      "a": [
       590,
       230
      ],
      "b": [
       720,
       230
      ],
      "label": null,
      "show": 1,
      "open": false
     },
     {
      "k": "arrow",
      "a": [
       370,
       210
      ],
      "b": [
       580,
       230
      ],
      "color": "#5f5a70",
      "label": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       395
      ],
      "s": "a relay: a small current flips a big switch",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "why",
     "text": "On when they match · off when they differ",
     "kind": "good"
    },
    {
     "at": "relay",
     "text": "Relay: a small current flips a big switch",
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
     "text": "✗ Parallel = AND   ✓ parallel = OR · series = AND",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Machine runs only if both safety buttons are pressed → series or parallel?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Series: current must pass through both",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "That's AND: both hands on the buttons",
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
     "text": "Series = AND · parallel = OR · two SPDT switches + two travelers = a staircase light",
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
