window.LESSON = {
 "title": "How a House Is Wired",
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
    "w": 880,
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       60
      ],
      "w": 150,
      "h": 410,
      "text": null,
      "fill": "#e9e4f5",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       105,
       90
      ],
      "s": "panel",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       70,
       170
      ],
      "w": 70,
      "h": 110,
      "text": "15 A",
      "fill": "#ece4fb",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        140,
        200
       ],
       [
        820,
        200
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "wire",
      "pts": [
       [
        140,
        400
       ],
       [
        820,
        400
       ]
      ],
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       830,
       200
      ],
      "s": "hot",
      "size": 24,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       830,
       400
      ],
      "s": "neutral",
      "size": 24,
      "color": "#3b6fd8",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        200
       ],
       [
        300,
        250
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       230,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "heater 1",
      "fill": "#fbd7a8",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        350
       ],
       [
        300,
        400
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        200
       ],
       [
        520,
        250
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       450,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "heater 2",
      "fill": "#fbd7a8",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        350
       ],
       [
        520,
        400
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        200
       ],
       [
        700,
        250
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       630,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "lamp off",
      "fill": "#ece4fb",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        350
       ],
       [
        700,
        400
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        140,
        200
       ],
       [
        300,
        200
       ],
       [
        300,
        400
       ],
       [
        140,
        400
       ]
      ],
      "n": 8,
      "v": 70,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 9
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Two heaters on one circuit → click! Why?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Parallel wiring · hot, neutral, ground · breakers",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "head": "Hot, neutral, ground",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       280,
       40
      ],
      "w": 300,
      "h": 300,
      "text": null,
      "fill": "#f4f1ea",
      "size": 30,
      "tc": null
     },
     {
      "k": "rect",
      "at": [
       350,
       100
      ],
      "w": 22,
      "h": 80,
      "text": null,
      "fill": "#2a2440",
      "size": 30,
      "tc": null
     },
     {
      "k": "rect",
      "at": [
       488,
       100
      ],
      "w": 22,
      "h": 80,
      "text": null,
      "fill": "#2a2440",
      "size": 30,
      "tc": null
     },
     {
      "k": "circle",
      "at": [
       430,
       260
      ],
      "r": 24,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       250,
       140
      ],
      "s": "hot (brings current)",
      "size": 26,
      "color": "#b3402e",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       610,
       140
      ],
      "s": "neutral (returns it)",
      "size": 26,
      "color": "#3b6fd8",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       610,
       260
      ],
      "s": "ground (safety)",
      "size": 26,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Outlets in parallel: each gets 120 V",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Hot brings current · neutral returns it",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Ground: a safety path",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY IDEAS",
   "items": [
    {
     "at": "k4",
     "text": "Breaker: cuts power when the current is too high",
     "kind": "good"
    }
   ],
   "from": "k4"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "Will it trip?",
   "diagram": {
    "w": 880,
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       60
      ],
      "w": 150,
      "h": 410,
      "text": null,
      "fill": "#e9e4f5",
      "size": 30,
      "tc": null
     },
     {
      "k": "label",
      "at": [
       105,
       90
      ],
      "s": "panel",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       70,
       170
      ],
      "w": 70,
      "h": 110,
      "text": "15 A",
      "fill": "#ece4fb",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        140,
        200
       ],
       [
        820,
        200
       ]
      ],
      "color": "#b3402e"
     },
     {
      "k": "wire",
      "pts": [
       [
        140,
        400
       ],
       [
        820,
        400
       ]
      ],
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       830,
       200
      ],
      "s": "hot",
      "size": 24,
      "color": "#b3402e",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       830,
       400
      ],
      "s": "neutral",
      "size": 24,
      "color": "#3b6fd8",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        200
       ],
       [
        300,
        250
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       230,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "heater 1",
      "fill": "#fbd7a8",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        300,
        350
       ],
       [
        300,
        400
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        200
       ],
       [
        520,
        250
       ]
      ],
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       450,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "heater 2",
      "fill": "#fbd7a8",
      "size": 24,
      "tc": "#2a2440",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        350
       ],
       [
        520,
        400
       ]
      ],
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        200
       ],
       [
        700,
        250
       ]
      ]
     },
     {
      "k": "rect",
      "at": [
       630,
       250
      ],
      "w": 140,
      "h": 100,
      "text": "lamp off",
      "fill": "#ece4fb",
      "size": 24,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        350
       ],
       [
        700,
        400
       ]
      ]
     },
     {
      "k": "flow",
      "pts": [
       [
        140,
        200
       ],
       [
        300,
        200
       ],
       [
        300,
        400
       ],
       [
        140,
        400
       ]
      ],
      "n": 8,
      "v": 70,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 9
     },
     {
      "k": "flow",
      "pts": [
       [
        140,
        200
       ],
       [
        520,
        200
       ],
       [
        520,
        400
       ],
       [
        140,
        400
       ]
      ],
      "n": 12,
      "v": 70,
      "loop": false,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 9,
      "show": 2
     },
     {
      "k": "readout",
      "at": [
       430,
       470
      ],
      "fmt": "12.5 A",
      "a": 0,
      "dec": 1,
      "size": 30,
      "hide": 2
     },
     {
      "k": "readout",
      "at": [
       430,
       470
      ],
      "fmt": "25 A > 15 A: trips!",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 2,
      "color": "#ffb3a0"
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "15 A circuit · 120 V · two 1500 W heaters",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "1500 ÷ 120 = 12.5 A each",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "12.5 + 12.5 = 25 A > 15 A → trips",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why",
     "text": "More devices → more current · breakers stop overheating",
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
     "text": "✗ More devices → less current   ✓ in parallel, currents add",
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
     "text": "1000 W microwave + 800 W toaster on a 20 A circuit → trip?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "1800 ÷ 120 = 15 A",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "15 A < 20 A → holds",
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
     "text": "Parallel · hot, neutral, ground · currents add · breakers set the limit",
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
