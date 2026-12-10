window.LESSON = {
 "title": "Exactly 16 Divisors: Find the Smallest",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 1",
 "cover": true,
 "badge": "TOOL: Divisor formula",
 "cta": {
  "top": "Watch the one-minute Short · practice free",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 1",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Least positive integer with exactly",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "16 positive divisors?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       330
      ],
      "s": "12 has 6 divisors:",
      "size": 32,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       390
      ],
      "s": "1, 2, 3, 4, 6, 12",
      "size": 34,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "16 divisors → ?",
      "size": 60,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Which small number has exactly 16 divisors?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Least positive integer with exactly 16 positive divisors?",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: the divisor formula",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Count divisors from exponents",
   "diagram": {
    "w": 900,
    "h": 640,
    "parts": [
     {
      "k": "label",
      "at": [
       40,
       60
      ],
      "s": "12 = 2² × 3",
      "size": 44,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       170
      ],
      "s": "exponents  2  and  1",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       260
      ],
      "s": "(2 + 1) × (1 + 1) = 6 divisors",
      "size": 38,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       350
      ],
      "s": "1, 2, 3, 4, 6, 12",
      "size": 32,
      "color": "#5f5a70",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       470
      ],
      "s": "small number → big exponent",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       530
      ],
      "s": "on the smallest prime",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "12 = 2² × 3",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "(exponent + 1) multiplied → 3 × 2 = 6",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Biggest exponent → smallest prime",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "List the patterns",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 1",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Least positive integer with exactly",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "16 positive divisors?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       210
      ],
      "s": "16 =",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       210
      ],
      "s": "number",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       700,
       210
      ],
      "s": "value",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       280
      ],
      "s": "16",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       376
      ],
      "s": "8 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       472
      ],
      "s": "4 × 4",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       568
      ],
      "s": "4 × 2 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       664
      ],
      "s": "2 × 2 × 2 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Each factor = exponent + 1"
    },
    {
     "at": "s2",
     "text": "16 · 8×2 · 4×4 · 4×2×2 · 2×2×2×2"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Build each number",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 1",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Least positive integer with exactly",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "16 positive divisors?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       210
      ],
      "s": "16 =",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       210
      ],
      "s": "number",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       700,
       210
      ],
      "s": "value",
      "size": 26,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       280
      ],
      "s": "16",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       280
      ],
      "s": "2¹⁵",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       700,
       280
      ],
      "s": "32,768",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       376
      ],
      "s": "8 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       376
      ],
      "s": "2⁷ × 3",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       700,
       376
      ],
      "s": "384",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       472
      ],
      "s": "4 × 4",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       472
      ],
      "s": "2³ × 3³",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       700,
       472
      ],
      "s": "216",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       20,
       528
      ],
      "w": 860,
      "h": 80,
      "text": null,
      "fill": "rgba(26,127,75,.12)",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 16,
      "show": 5
     },
     {
      "k": "label",
      "at": [
       40,
       568
      ],
      "s": "4 × 2 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       568
      ],
      "s": "2³ × 3 × 5",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       700,
       568
      ],
      "s": "120",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       664
      ],
      "s": "2 × 2 × 2 × 2",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       330,
       664
      ],
      "s": "2 × 3 × 5 × 7",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       700,
       664
      ],
      "s": "210",
      "size": 34,
      "color": "#5f5a70",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "2¹⁵ = 32,768 · too big"
    },
    {
     "at": "s4",
     "text": "2⁷ × 3 = 384"
    },
    {
     "at": "s5",
     "text": "2³ × 3³ = 216"
    },
    {
     "at": "s6",
     "text": "2³ × 3 × 5 = 120"
    },
    {
     "at": "s7",
     "text": "2 × 3 × 5 × 7 = 210"
    },
    {
     "at": "why",
     "text": "Smallest: 120",
     "kind": "good"
    }
   ],
   "from": "s3"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Stop at the first pattern → check them all",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Big exponent on a big prime → 5³ × 2 × 3 = 750",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "YOUR TURN",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "Least positive integer with exactly",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "18 positive divisors?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       260
      ],
      "s": "18 = 3 × 3 × 2",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       360
      ],
      "s": "2² × 3² × 5",
      "size": 44,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       470
      ],
      "s": "= 4 × 9 × 5 = 180",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Least positive integer with exactly 18 divisors?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "18 = 3 × 3 × 2 → 2² × 3² × 5"
    },
    {
     "at": "ans2",
     "text": "180",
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
     "text": "(exponent + 1) multiplied · list the patterns · big exponents on small primes · compare",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
