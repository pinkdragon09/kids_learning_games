window.LESSON = {
 "title": "Rank the Bulbs",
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
      "k": "circle",
      "at": [
       300,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       300,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       560,
       290
      ],
      "r": 40,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       560,
       290
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "circle",
      "at": [
       760,
       290
      ],
      "r": 40,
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
        250,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       250,
       110
      ],
      "b": [
       350,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        350,
        110
       ],
       [
        760,
        110
       ],
       [
        760,
        240
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        240
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       560,
       240
      ],
      "b": [
       560,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        340
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       760,
       240
      ],
      "b": [
       760,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        760,
        340
       ],
       [
        760,
        470
       ],
       [
        90,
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
      "k": "label",
      "at": [
       300,
       50
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       510,
       290
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       810,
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
        560,
        110
       ],
       [
        560,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 14,
      "v": 70,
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
        560,
        110
       ],
       [
        760,
        110
       ],
       [
        760,
        470
       ],
       [
        560,
        470
       ]
      ],
      "n": 6,
      "v": 35,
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
        90,
        470
       ],
       [
        90,
        110
       ],
       [
        560,
        110
       ],
       [
        560,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 14,
      "v": 50,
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
     "text": "Three identical bulbs: which is brightest?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "A in series with B || C · rank them · then remove C",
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
     "text": "Brightness = power · follow the current",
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
     "text": "Same current (or voltage) → same brightness",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Power grows with current² · double I → 4× power",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Rank, then remove C",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "circle",
      "at": [
       300,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "hide": 3
     },
     {
      "k": "circle",
      "at": [
       300,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 3
     },
     {
      "k": "circle",
      "at": [
       560,
       290
      ],
      "r": 40,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 3
     },
     {
      "k": "circle",
      "at": [
       560,
       290
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 3
     },
     {
      "k": "circle",
      "at": [
       760,
       290
      ],
      "r": 40,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "hide": 3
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
        250,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       250,
       110
      ],
      "b": [
       350,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        350,
        110
       ],
       [
        760,
        110
       ],
       [
        760,
        240
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        240
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       560,
       240
      ],
      "b": [
       560,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        340
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       760,
       240
      ],
      "b": [
       760,
       340
      ],
      "label": null,
      "hide": 3
     },
     {
      "k": "wire",
      "pts": [
       [
        760,
        340
       ],
       [
        760,
        470
       ],
       [
        90,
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
      "k": "label",
      "at": [
       300,
       50
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       510,
       290
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       810,
       290
      ],
      "s": "C",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left",
      "hide": 3
     },
     {
      "k": "label",
      "at": [
       810,
       290
      ],
      "s": "removed",
      "size": 26,
      "color": "#b3402e",
      "align": "left",
      "show": 3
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
        560,
        110
       ],
       [
        560,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 14,
      "v": 70,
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
        560,
        110
       ],
       [
        760,
        110
       ],
       [
        760,
        470
       ],
       [
        560,
        470
       ]
      ],
      "n": 6,
      "v": 35,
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
        90,
        470
       ],
       [
        90,
        110
       ],
       [
        560,
        110
       ],
       [
        560,
        470
       ],
       [
        90,
        470
       ]
      ],
      "n": 14,
      "v": 50,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10,
      "show": 3
     },
     {
      "k": "label",
      "at": [
       300,
       200
      ],
      "s": "4 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2,
      "hide": 3
     },
     {
      "k": "label",
      "at": [
       600,
       420
      ],
      "s": "2 V",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2,
      "hide": 3
     },
     {
      "k": "label",
      "at": [
       300,
       200
      ],
      "s": "3 V",
      "size": 30,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       600,
       420
      ],
      "s": "3 V",
      "size": 30,
      "color": "#b3402e",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "All current through A · B and C split it",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "A: 2× current, 4× power → A > B = C",
     "kind": "answer"
    },
    {
     "at": "s3",
     "text": "A: 4 V · B, C: 2 V each",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "Remove C → A and B in series: 3 V each",
     "kind": "eq"
    },
    {
     "at": "s5",
     "text": "A dims (4 → 3 V) · B brightens (2 → 3 V)",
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
     "text": "Remove C → more resistance → less current through A → more voltage for B",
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
     "text": "✗ Closest to the battery = brightest   ✓ only the current matters",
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
       560,
       290
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       760,
       200
      ],
      "r": 40,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       760,
       380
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
        760,
        110
       ],
       [
        760,
        150
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        110
       ],
       [
        560,
        240
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       560,
       240
      ],
      "b": [
       560,
       340
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        340
       ],
       [
        560,
        470
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       760,
       150
      ],
      "b": [
       760,
       250
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        760,
        250
       ],
       [
        760,
        330
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       760,
       330
      ],
      "b": [
       760,
       430
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        760,
        430
       ],
       [
        760,
        470
       ],
       [
        90,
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
      "k": "label",
      "at": [
       510,
       290
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       810,
       200
      ],
      "s": "B",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       810,
       380
      ],
      "s": "C",
      "size": 36,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       560,
       520
      ],
      "s": "A: 6 V",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       760,
       520
      ],
      "s": "B, C: 3 V each",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "A in parallel with (B and C in series) → rank",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "A: 6 V · B, C: 3 V each",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "A brightest (4× power) · B = C",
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
     "text": "Follow the current · power grows with I² or V² · removing a bulb changes the rest",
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
