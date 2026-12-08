window.LESSON = {
 "title": "Charge, Energy and Power in One Chain",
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
      "k": "circle",
      "at": [
       430,
       110
      ],
      "r": 54,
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
        380,
        110
       ]
      ]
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
        470
       ],
       [
        90,
        470
       ]
      ]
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
      "v": 70,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       250,
       300
      ],
      "fmt": "{} A",
      "a": 5,
      "dec": 1,
      "label": "current",
      "size": 30
     },
     {
      "k": "readout",
      "at": [
       610,
       300
      ],
      "fmt": "{} s",
      "a": 600,
      "dec": 0,
      "f": "lin",
      "dur": 8,
      "label": "time (sped up)",
      "size": 30
     },
     {
      "k": "readout",
      "at": [
       430,
       410
      ],
      "fmt": "{} C",
      "a": 3000,
      "dec": 0,
      "f": "lin",
      "dur": 8,
      "label": "charge passed",
      "size": 34
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Current · charge · voltage · energy · power: all linked",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "12 V headlight · 5 A · 10 min → charge, energy, power?",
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
     "text": "Minutes → seconds · then charge → energy → power",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Three links",
   "diagram": {
    "w": 860,
    "h": 470,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 90,
      "text": "Q = I × t   (coulombs)",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 820,
      "h": 90,
      "text": "W = Q × V   (joules)",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#6b3fc4",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       260
      ],
      "w": 820,
      "h": 90,
      "text": "P = V × I   (watts)",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#6b3fc4",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       430,
       410
      ],
      "s": "a volt is a joule per coulomb · a watt is a joule per second",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Q = I × t",
     "kind": "eq"
    },
    {
     "at": "k2",
     "text": "W = Q × V",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "P = V × I",
     "kind": "eq"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Follow the chain",
   "diagram": {
    "w": 860,
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 86,
      "text": "10 min = 600 s · Q = 5 × 600 = 3000 C",
      "fill": "#ece4fb",
      "size": 32,
      "tc": "#6b3fc4",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       20,
       130
      ],
      "w": 820,
      "h": 86,
      "text": "W = 3000 × 12 = 36,000 J",
      "fill": "#ece4fb",
      "size": 32,
      "tc": "#6b3fc4",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       240
      ],
      "w": 820,
      "h": 86,
      "text": "P = 12 × 5 = 60 W",
      "fill": "#ece4fb",
      "size": 32,
      "tc": "#6b3fc4",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       20,
       360
      ],
      "w": 820,
      "h": 86,
      "text": "check: 60 W × 600 s = 36,000 J ✓",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Q = 5 A × 600 s = 3000 C",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "W = 3000 C × 12 V = 36,000 J",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "P = 12 V × 5 A = 60 W",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "Check: 60 × 600 = 36,000 J",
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
     "text": "1 V = 1 J per C · 1 W = 1 J per s",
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
     "text": "✗ 5 A × 10 min   ✓ 5 A × 600 s",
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
    "h": 480,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 820,
      "h": 86,
      "text": "9 V · 0.2 A · 5 min",
      "fill": "#ece4fb",
      "size": 34,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 820,
      "h": 86,
      "text": "300 s · Q = 60 C · W = 540 J",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       260
      ],
      "w": 820,
      "h": 86,
      "text": "P = 1.8 W · 1.8 × 300 = 540 J ✓",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "9 V toy · 0.2 A · 5 min → Q, W, P?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Q = 60 C · W = 540 J",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "P = 1.8 W · check 540 J",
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
     "text": "Q = I t · W = Q V · P = V I · always seconds",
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
