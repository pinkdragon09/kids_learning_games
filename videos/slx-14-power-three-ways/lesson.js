window.LESSON = {
 "title": "Power Three Ways",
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
        300,
        110
       ]
      ]
     },
     {
      "k": "R",
      "a": [
       300,
       110
      ],
      "b": [
       560,
       110
      ],
      "label": "6 Ω heater"
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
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
      "v": 60,
      "loop": true,
      "dir": 1,
      "color": "#b3402e",
      "sign": "+",
      "r": 10
     },
     {
      "k": "readout",
      "at": [
       430,
       300
      ],
      "fmt": "{} A",
      "a": 2,
      "dec": 1,
      "label": "current",
      "size": 34,
      "show": 0
     },
     {
      "k": "readout",
      "at": [
       430,
       420
      ],
      "fmt": "{} W",
      "a": 24,
      "dec": 0,
      "label": "power",
      "size": 34,
      "show": 1,
      "color": "#ffb3a0"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Three power formulas: pick the right one",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "6 Ω heater on 12 V → power, three ways",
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
     "text": "Ohm's law for I · then try all three formulas",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Which formula?",
   "diagram": {
    "w": 860,
    "h": 470,
    "parts": [
     {
      "k": "label",
      "at": [
       20,
       40
      ],
      "s": "you know …",
      "size": 28,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       20,
       70
      ],
      "w": 260,
      "h": 170,
      "text": null,
      "fill": "#ece4fb",
      "size": 30,
      "tc": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       150.0,
       149.0
      ],
      "s": "V and I",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       150.0,
       189.0
      ],
      "s": "P = V × I",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       300,
       70
      ],
      "w": 260,
      "h": 170,
      "text": null,
      "fill": "#bfe5c9",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430.0,
       149.0
      ],
      "s": "I and R",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430.0,
       189.0
      ],
      "s": "P = I² × R",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       580,
       70
      ],
      "w": 260,
      "h": 170,
      "text": null,
      "fill": "#d4e1fa",
      "size": 30,
      "tc": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       710.0,
       149.0
      ],
      "s": "V and R",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       710.0,
       189.0
      ],
      "s": "P = V² ÷ R",
      "size": 32,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       430,
       330
      ],
      "s": "Ohm's law (V = I × R) turns one into the others",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "P = V × I",
     "kind": "eq"
    },
    {
     "at": "k2",
     "text": "V = I R → P = I² × R",
     "kind": "eq"
    },
    {
     "at": "k3",
     "text": "I = V ÷ R → P = V² ÷ R",
     "kind": "eq"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "All three agree",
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
      "text": "I = 12 ÷ 6 = 2 A",
      "fill": "#ece4fb",
      "size": 34,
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
      "text": "V × I = 12 × 2 = 24 W",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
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
      "text": "I² × R = 4 × 6 = 24 W",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       20,
       350
      ],
      "w": 820,
      "h": 86,
      "text": "V² ÷ R = 144 ÷ 6 = 24 W",
      "fill": "#bfe5c9",
      "size": 34,
      "tc": "#1a7f4b",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "I = 12 ÷ 6 = 2 A",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "V × I = 24 W",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "I² R = 24 W",
     "kind": "eq"
    },
    {
     "at": "s4",
     "text": "V² ÷ R = 24 W ✓",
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
     "text": "One formula, three disguises · use what you know",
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
     "text": "✗ I × R = 2 × 6 = 12 W   ✓ I² × R = 4 × 6 = 24 W",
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
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 400,
      "h": 110,
      "text": "3 A · 4 Ω",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       440,
       20
      ],
      "w": 400,
      "h": 110,
      "text": "120 V · 240 Ω",
      "fill": "#ece4fb",
      "size": 36,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       20,
       170
      ],
      "w": 820,
      "h": 90,
      "text": "I² × R = 9 × 4 = 36 W",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       20,
       290
      ],
      "w": 820,
      "h": 90,
      "text": "V² ÷ R = 14,400 ÷ 240 = 60 W",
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
     "text": "3 A through 4 Ω · 120 V across 240 Ω → power?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "36 W (I² R)",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "60 W (V² ÷ R)",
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
     "text": "P = V I = I² R = V² ÷ R · use what you know",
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
