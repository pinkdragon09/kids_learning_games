window.LESSON = {
 "title": "What Is Current, Really?",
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
        380,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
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
       430,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       380,
       110
      ],
      "b": [
       480,
       110
      ],
      "label": null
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
      "n": 16,
      "v": 50,
      "loop": true,
      "dir": 1,
      "r": 9
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Light on instantly · electrons barely move?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "What current is · how big an amp is · how to measure it",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "head": "Charge per second",
   "diagram": {
    "w": 860,
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       160
      ],
      "w": 800,
      "h": 80,
      "text": null,
      "fill": "#f3e3cf",
      "size": 30,
      "tc": null
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        130
       ],
       [
        430,
        270
       ]
      ],
      "w": 4,
      "color": "#b3402e",
      "dash": [
       10,
       8
      ]
     },
     {
      "k": "label",
      "at": [
       430,
       110
      ],
      "s": "checkpoint",
      "size": 26,
      "color": "#b3402e",
      "align": "center"
     },
     {
      "k": "flow",
      "pts": [
       [
        40,
        200
       ],
       [
        820,
        200
       ]
      ],
      "n": 14,
      "v": 56,
      "loop": true,
      "dir": 1,
      "r": 9
     },
     {
      "k": "readout",
      "at": [
       430,
       360
      ],
      "fmt": "{} C passed",
      "a": 30,
      "dec": 0,
      "f": "lin",
      "dur": 30,
      "label": "1 A: one coulomb every second",
      "size": 34
     },
     {
      "k": "label",
      "at": [
       430,
       450
      ],
      "s": "1 C ≈ 6.24 × 10¹⁸ electrons",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Current = charge past a point each second",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "1 A = 1 coulomb per second",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "1 C ≈ 6.24 × 10¹⁸ electrons",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "Q = I × t",
   "diagram": {
    "w": 860,
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       60
      ],
      "w": 800,
      "h": 80,
      "text": null,
      "fill": "#f3e3cf",
      "size": 30,
      "tc": null
     },
     {
      "k": "flow",
      "pts": [
       [
        40,
        100
       ],
       [
        820,
        100
       ]
      ],
      "n": 14,
      "v": 112,
      "loop": true,
      "start": 0,
      "dir": 1,
      "r": 9
     },
     {
      "k": "readout",
      "at": [
       250,
       250
      ],
      "fmt": "{} s",
      "a": 30,
      "dec": 0,
      "f": "lin",
      "dur": 6,
      "start": 0,
      "label": "time (sped up)",
      "size": 34
     },
     {
      "k": "readout",
      "at": [
       610,
       250
      ],
      "fmt": "{} C",
      "a": 60,
      "dec": 0,
      "f": "lin",
      "dur": 6,
      "start": 0,
      "label": "charge passed",
      "size": 34
     },
     {
      "k": "rect",
      "at": [
       130,
       360
      ],
      "w": 600,
      "h": 90,
      "text": "2 C/s × 30 s = 60 C",
      "fill": "#bfe5c9",
      "size": 40,
      "tc": "#1a7f4b",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "2 A for 30 s → charge?",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "Q = I × t = 2 × 30 = 60 C",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "head": "A tube full of marbles",
   "diagram": {
    "w": 860,
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       30,
       160
      ],
      "w": 700,
      "h": 80,
      "text": null,
      "fill": "#f3e3cf",
      "size": 30,
      "tc": null
     },
     {
      "k": "flow",
      "pts": [
       [
        50,
        200
       ],
       [
        710,
        200
       ]
      ],
      "n": 22,
      "v": 10,
      "loop": true,
      "start": 0,
      "dir": 1,
      "r": 13
     },
     {
      "k": "circle",
      "at": [
       790,
       200
      ],
      "r": 52,
      "fill": "#ffe680",
      "text": null,
      "stroke": false,
      "show": 0
     },
     {
      "k": "bulb",
      "a": [
       740,
       200
      ],
      "b": [
       840,
       200
      ],
      "label": null
     },
     {
      "k": "label",
      "at": [
       380,
       120
      ],
      "s": "the wire is already full of electrons",
      "size": 28,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       380,
       330
      ],
      "s": "push one end → the far end moves at once",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       380,
       390
      ],
      "s": "each electron drifts less than 1 mm per second",
      "size": 28,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "why1",
     "text": "The wire is already full of electrons",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "The push travels fast · each electron drifts < 1 mm/s",
     "kind": "good"
    }
   ],
   "from": "why1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Which way does it flow?",
   "diagram": {
    "w": 860,
    "h": 560,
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
        380,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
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
       430,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       380,
       110
      ],
      "b": [
       480,
       110
      ],
      "label": null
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
      "n": 14,
      "v": 40,
      "loop": true,
      "start": 0,
      "dir": -1,
      "color": "#3b6fd8",
      "sign": "−",
      "r": 13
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
      "n": 10,
      "v": 40,
      "loop": true,
      "start": 1,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 13,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       250
      ],
      "s": "electrons: − to +",
      "size": 32,
      "color": "#3b6fd8",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       310
      ],
      "s": "conventional current: + to −",
      "size": 32,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "c1",
     "text": "Electrons: − to + (around the loop)",
     "kind": "bullet"
    },
    {
     "at": "c2",
     "text": "Conventional current: + to − (used on diagrams)",
     "kind": "good"
    }
   ],
   "from": "c1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Measuring current",
   "diagram": {
    "w": 860,
    "h": 560,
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
        380,
        110
       ]
      ]
     },
     {
      "k": "circle",
      "at": [
       430,
       110
      ],
      "r": 50,
      "fill": "#ffe680",
      "text": null,
      "stroke": false
     },
     {
      "k": "bulb",
      "a": [
       380,
       110
      ],
      "b": [
       480,
       110
      ],
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        230
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        330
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
      "k": "meter",
      "at": [
       790,
       280
      ],
      "letter": "A"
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
      "n": 16,
      "v": 60,
      "loop": true,
      "dir": 1,
      "r": 9
     },
     {
      "k": "readout",
      "at": [
       640,
       280
      ],
      "fmt": "{} A",
      "a": 0.5,
      "dec": 2,
      "label": "ammeter",
      "size": 30,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       400
      ],
      "s": "in series: all the charge goes through it",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "am1",
     "text": "Ammeter goes IN SERIES: every charge passes through",
     "kind": "good"
    }
   ],
   "from": "am1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Ammeter across a part   ✓ in series (across = a short circuit)",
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
        170,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       170,
       110
      ],
      "b": [
       330,
       110
      ],
      "label": "R₁"
     },
     {
      "k": "wire",
      "pts": [
       [
        330,
        110
       ],
       [
        380,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       380,
       110
      ],
      "b": [
       540,
       110
      ],
      "label": "R₂"
     },
     {
      "k": "wire",
      "pts": [
       [
        540,
        110
       ],
       [
        790,
        110
       ],
       [
        790,
        230
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        790,
        330
       ],
       [
        790,
        470
       ],
       [
        510,
        470
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        410,
        470
       ],
       [
        90,
        470
       ]
      ]
     },
     {
      "k": "meter",
      "at": [
       790,
       280
      ],
      "letter": "A"
     },
     {
      "k": "meter",
      "at": [
       460,
       470
      ],
      "letter": "A"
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
      "n": 16,
      "v": 60,
      "loop": true,
      "dir": 1,
      "r": 9
     },
     {
      "k": "readout",
      "at": [
       650,
       280
      ],
      "fmt": "0.30 A",
      "a": 0,
      "dec": 1,
      "size": 30
     },
     {
      "k": "readout",
      "at": [
       460,
       380
      ],
      "fmt": "? A",
      "a": 0,
      "dec": 1,
      "size": 30,
      "hide": 1
     },
     {
      "k": "readout",
      "at": [
       460,
       380
      ],
      "fmt": "0.30 A",
      "a": 0,
      "dec": 1,
      "size": 30,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       545
      ],
      "s": "same current everywhere in a series loop",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Series loop · one ammeter reads 0.30 A → the other?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Also 0.30 A: one path, same current",
     "kind": "answer"
    },
    {
     "at": "ans2",
     "text": "Charge can't pile up or vanish",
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
     "text": "Current = charge per second · 1 A = 1 C/s · slow drift, instant push · ammeters in series",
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
