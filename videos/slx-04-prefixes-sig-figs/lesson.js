window.LESSON = {
 "title": "Metric Prefixes and Sig Figs, Step by Step",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "items": [
    {
     "at": "hook",
     "text": "0.019148 A loses points: too many digits, no prefix",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "9.0 V across 470 Ω → current, with a prefix and correct sig figs",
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
     "text": "Ohm's law → round to the fewest sig figs → friendly prefix",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Prefixes",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "table",
      "at": [
       20,
       20
      ],
      "cw": 270,
      "ch": 68,
      "head": true,
      "size": 32,
      "rows": [
       [
        "prefix",
        "symbol",
        "times the unit"
       ],
       [
        "mega",
        "M",
        "1,000,000"
       ],
       [
        "kilo",
        "k",
        "1,000"
       ],
       [
        "(none)",
        "",
        "1"
       ],
       [
        "milli",
        "m",
        "0.001"
       ],
       [
        "micro",
        "µ",
        "0.000 001"
       ],
       [
        "nano",
        "n",
        "0.000 000 001"
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       430,
       510
      ],
      "s": "each step: × 1000",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Mega · kilo · milli · micro · nano",
     "kind": "bullet",
     "hi": [
      "row1",
      "row2",
      "row4",
      "row5",
      "row6"
     ]
    },
    {
     "at": "k2",
     "text": "4.7 kΩ = 4700 Ω · 20 mA = 0.020 A",
     "kind": "eq",
     "hi": [
      "row2",
      "row4"
     ]
    },
    {
     "at": "k2b",
     "text": "2.2 MΩ = 2,200,000 Ω",
     "kind": "eq",
     "hi": [
      "row1"
     ]
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Significant figures",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       215.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       301.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": ".",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       387.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       473.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       473.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       559.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       559.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "9",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       300
      ],
      "s": "leading zeros don't count → 2 significant figures",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       380
      ],
      "s": "× or ÷: keep the fewest sig figs · 9.0 has 2",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "Leading zeros don't count · 0.019 → 2 sig figs",
     "kind": "bullet"
    },
    {
     "at": "k4",
     "text": "× or ÷ → fewest sig figs in the data",
     "kind": "good"
    }
   ],
   "from": "k3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Ohm's law, then tidy up",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       43.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       129.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": ".",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       215.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       301.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       301.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       387.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "9",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       387.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "9",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       473.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       473.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "1",
      "fill": "#c9c4d6",
      "size": 50,
      "tc": "#5f5a70",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       559.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "4",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       559.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "4",
      "fill": "#c9c4d6",
      "size": 50,
      "tc": "#5f5a70",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       645.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "8",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       645.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "8",
      "fill": "#c9c4d6",
      "size": 50,
      "tc": "#5f5a70",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       731.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "…",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       731.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "…",
      "fill": "#c9c4d6",
      "size": 50,
      "tc": "#5f5a70",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       70
      ],
      "s": "9.0 V ÷ 470 Ω =",
      "size": 36,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       180,
       320
      ],
      "w": 500,
      "h": 100,
      "text": "0.019 A = 19 mA",
      "fill": "#bfe5c9",
      "size": 44,
      "tc": "#1a7f4b",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "9.0 ÷ 470 = 0.019148… A",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "9.0 has 2 sig figs → 0.019 A",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "0.019 A = 19 mA",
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
     "text": "Answers can't be more precise than the measurements",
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
     "text": "✗ 0.019 A = 0.000019 mA   ✓ smaller unit → bigger number: 19 mA",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 0.019 has 4 sig figs   ✓ leading zeros don't count: 2",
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
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       172.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       258.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": ".",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       344.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       430.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "0",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       516.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "3",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       516.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "3",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       602.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "5",
      "fill": "#ffffff",
      "size": 50,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       602.0,
       120
      ],
      "w": 76,
      "h": 120,
      "text": "5",
      "fill": "#bfe5c9",
      "size": 50,
      "tc": "#1a7f4b",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       430,
       70
      ],
      "s": "0.0035 A = ? mA",
      "size": 36,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       230,
       320
      ],
      "w": 400,
      "h": 100,
      "text": "3.5 mA",
      "fill": "#bfe5c9",
      "size": 44,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       470
      ],
      "s": "2 significant figures",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "0.0035 A → mA? how many sig figs?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Decimal 3 places right → 3.5 mA",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "2 sig figs (the 3 and the 5)",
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
     "text": "Prefixes step by 1000 · smaller unit → bigger number · fewest sig figs → friendly prefix",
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
