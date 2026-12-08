window.LESSON = {
 "title": "Open and Short Circuits, Step by Step",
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
    "h": 560,
    "parts": [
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
        120.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        800.0,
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
      "k": "wire",
      "pts": [
       [
        240.0,
        110
       ],
       [
        400.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520.0,
        110
       ],
       [
        680.0,
        110
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       180.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       120.0,
       110
      ],
      "b": [
       240.0,
       110
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       460.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       400.0,
       110
      ],
      "b": [
       520.0,
       110
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       740.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       680.0,
       110
      ],
      "b": [
       800.0,
       110
      ],
      "label": null
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "One bulb goes dark: open or short?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "3 identical bulbs in series on 6 V · one opens? one shorts?",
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
     "text": "Open = gap · short = plain wire · redo the voltages",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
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
        120.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        800.0,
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
      "k": "wire",
      "pts": [
       [
        240.0,
        110
       ],
       [
        400.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520.0,
        110
       ],
       [
        680.0,
        110
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       180.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       120.0,
       110
      ],
      "b": [
       240.0,
       110
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       460.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       400.0,
       110
      ],
      "b": [
       520.0,
       110
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       740.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       680.0,
       110
      ],
      "b": [
       800.0,
       110
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       180.0,
       205
      ],
      "s": "2 V",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       460.0,
       205
      ],
      "s": "2 V",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       740.0,
       205
      ],
      "s": "2 V",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Open: a break, no current",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Short: almost zero resistance, current skips the part",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Series: 6 V ÷ 3 = 2 V each",
     "kind": "eq"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Series: one opens",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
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
        120.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        800.0,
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
      "k": "wire",
      "pts": [
       [
        240.0,
        110
       ],
       [
        400.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520.0,
        110
       ],
       [
        680.0,
        110
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       120.0,
       110
      ],
      "b": [
       240.0,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        400.0,
        110
       ],
       [
        436.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        484.0,
        110
       ],
       [
        520.0,
        110
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       436.0,
       110
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       484.0,
       110
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       460.0,
       62
      ],
      "s": "open",
      "size": 28,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "bulb",
      "a": [
       680.0,
       110
      ],
      "b": [
       800.0,
       110
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       180.0,
       205
      ],
      "s": "0 V",
      "size": 34,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       460.0,
       205
      ],
      "s": "6 V",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       740.0,
       205
      ],
      "s": "0 V",
      "size": 34,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "No current → all bulbs out",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "Voltmeter: 6 V across the gap, 0 V across good bulbs",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Series: one shorts",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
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
        120.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        800.0,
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
      "k": "wire",
      "pts": [
       [
        240.0,
        110
       ],
       [
        400.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520.0,
        110
       ],
       [
        680.0,
        110
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       180.0,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       120.0,
       110
      ],
      "b": [
       240.0,
       110
      ],
      "label": null
     },
     {
      "k": "bulb",
      "a": [
       400.0,
       110
      ],
      "b": [
       520.0,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        400.0,
        110
       ],
       [
        400.0,
        40
       ],
       [
        520.0,
        40
       ],
       [
        520.0,
        110
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "label",
      "at": [
       460.0,
       26
      ],
      "s": "short",
      "size": 26,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       740.0,
       110
      ],
      "r": 66,
      "fill": "#ffc928",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       680.0,
       110
      ],
      "b": [
       800.0,
       110
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       180.0,
       205
      ],
      "s": "3 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       460.0,
       205
      ],
      "s": "0 V",
      "size": 34,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       740.0,
       205
      ],
      "s": "3 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       430,
       330
      ],
      "s": "(3 ÷ 2)² = 2.25 × as bright",
      "size": 36,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "Two bulbs share 6 V → 3 V each",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "P ∝ V² → (3 ÷ 2)² = 2.25 × as bright",
     "kind": "answer"
    }
   ],
   "from": "s3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Parallel: one opens",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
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
        150,
        110
       ]
      ]
     },
     {
      "k": "fuse",
      "a": [
       150,
       110
      ],
      "b": [
       270,
       110
      ],
      "label": "fuse"
     },
     {
      "k": "wire",
      "pts": [
       [
        270,
        110
       ],
       [
        700,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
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
        360,
        110
       ],
       [
        360,
        262
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        360,
        318
       ],
       [
        360,
        470
       ]
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       262
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "dot",
      "at": [
       360,
       318
      ],
      "r": 9,
      "color": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       400,
       300
      ],
      "s": "open",
      "size": 28,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       530,
       290
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       530,
       110
      ],
      "b": [
       530,
       470
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       700,
       290
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       700,
       110
      ],
      "b": [
       700,
       470
      ],
      "label": null
     }
    ]
   },
   "items": [
    {
     "at": "s5",
     "text": "Others still get 6 V → no change",
     "kind": "answer"
    }
   ],
   "from": "s5"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Parallel: one shorts",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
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
        150,
        110
       ]
      ]
     },
     {
      "k": "fuse",
      "a": [
       150,
       110
      ],
      "b": [
       270,
       110
      ],
      "label": "fuse"
     },
     {
      "k": "wire",
      "pts": [
       [
        270,
        110
       ],
       [
        700,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "bulb",
      "a": [
       360,
       110
      ],
      "b": [
       360,
       470
      ],
      "label": null
     },
     {
      "k": "bulb",
      "a": [
       530,
       110
      ],
      "b": [
       530,
       470
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        530,
        160
       ],
       [
        600,
        160
       ],
       [
        600,
        420
       ],
       [
        530,
        420
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "label",
      "at": [
       610,
       300
      ],
      "s": "short",
      "size": 28,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "bulb",
      "a": [
       700,
       110
      ],
      "b": [
       700,
       470
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       210,
       175
      ],
      "s": "blown!",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       530
      ],
      "s": "huge current → fuse blows → all out",
      "size": 30,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "s6",
     "text": "Short across the battery → fuse blows → all out",
     "kind": "warn"
    }
   ],
   "from": "s6"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Open: the whole push lands across the gap · short: a wire gets 0 V",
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
     "text": "✗ 0 V across an open   ✓ full battery voltage across the gap",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ A series short is harmless   ✓ the others get more voltage",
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
        110
       ],
       [
        135.0,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        785.0,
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
      "k": "circle",
      "at": [
       180.0,
       110
      ],
      "r": 62,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       553.3333333333333,
       110
      ],
      "r": 62,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       740.0,
       110
      ],
      "r": 62,
      "fill": "#ffc928",
      "text": null,
      "stroke": false,
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        225.0,
        110
       ],
       [
        321.66666666666663,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        411.66666666666663,
        110
       ],
       [
        508.33333333333326,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        598.3333333333333,
        110
       ],
       [
        695.0,
        110
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       180.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       135.0,
       110
      ],
      "b": [
       225.0,
       110
      ],
      "label": null
     },
     {
      "k": "bulb",
      "a": [
       321.66666666666663,
       110
      ],
      "b": [
       411.66666666666663,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        321.66666666666663,
        110
       ],
       [
        321.66666666666663,
        40
       ],
       [
        411.66666666666663,
        40
       ],
       [
        411.66666666666663,
        110
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "label",
      "at": [
       366.66666666666663,
       26
      ],
      "s": "short",
      "size": 26,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       553.3333333333333,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       508.33333333333326,
       110
      ],
      "b": [
       598.3333333333333,
       110
      ],
      "label": null
     },
     {
      "k": "circle",
      "at": [
       740.0,
       110
      ],
      "r": 48,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       695.0,
       110
      ],
      "b": [
       785.0,
       110
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       180.0,
       205
      ],
      "s": "4 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       553.3333333333333,
       205
      ],
      "s": "4 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       740.0,
       205
      ],
      "s": "4 V",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "4 identical bulbs in series on 12 V · one shorts → volts each? brighter or dimmer?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "3 bulbs share 12 V → 4 V each (was 3 V)",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "(4 ÷ 3)² ≈ 1.8 × as bright",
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
     "text": "Open = gap, gets all the voltage · short = wire, gets none · redo the voltages",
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
