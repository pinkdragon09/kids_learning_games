window.LESSON = {
 "title": "Digit Sum 10: Stars and Bars",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 25",
 "cover": true,
 "badge": "TOOL: Stars and bars, minus overflow",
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
      "s": "SPRINT · PROBLEM 25",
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
      "s": "How many positive integers less than 1000",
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
      "s": "have digits that add up to 10?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       320
      ],
      "s": "19 · 73 · 307 · 550 · …",
      "size": 40,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       420
      ],
      "s": "digits add to 10",
      "size": 32,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "how many?",
      "size": 60,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Below 1000, digit sum 10: how many?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "One line, plus a small fix",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: stars and bars, minus overflow",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "10 stars, 2 bars",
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
      "s": "SPRINT · PROBLEM 25",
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
      "s": "How many positive integers less than 1000",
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
      "s": "have digits that add up to 10?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       250
      ],
      "s": "19 → 019",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       95,
       360
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       150,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       205,
       360
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       260,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       315,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       370,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       425,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       480,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       535,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       590,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       645,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       700,
       360
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       420
      ],
      "s": "→ 0 1 9  (19)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       95,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       150,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       205,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       260,
       500
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       315,
       500
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       370,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       425,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       480,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       535,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       590,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       645,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       700,
       500
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "→ 3 0 7  (307)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       640
      ],
      "s": "10 | 0 | 0 → digit 10?  ✗",
      "size": 32,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Pad to 3 digits: 19 → 019",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "10 stars + 2 bars = 12 symbols",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "A digit can't be 10",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Count, then remove overflow",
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
      "s": "SPRINT · PROBLEM 25",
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
      "s": "How many positive integers less than 1000",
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
      "s": "have digits that add up to 10?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       95,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       150,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       205,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       260,
       290
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       315,
       290
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       370,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       425,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       480,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       535,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       590,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       645,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       700,
       290
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       350
      ],
      "s": "→ 3 0 7  (307)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       430
      ],
      "s": "C(12, 2) = 66",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       60.0,
       514.0
      ],
      "w": 220,
      "h": 52,
      "text": "10 | 0 | 0",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        70,
        558
       ],
       [
        270,
        522
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       340.0,
       514.0
      ],
      "w": 220,
      "h": 52,
      "text": "0 | 10 | 0",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        350,
        558
       ],
       [
        550,
        522
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       620.0,
       514.0
      ],
      "w": 220,
      "h": 52,
      "text": "0 | 0 | 10",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        630,
        558
       ],
       [
        830,
        522
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       660
      ],
      "s": "66 − 3 = 63",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Bars in 2 of 12 places: C(12, 2) = 66"
    },
    {
     "at": "s2",
     "text": "Overflow: one digit gets all 10"
    },
    {
     "at": "s3",
     "text": "3 ways: hundreds, tens, ones"
    },
    {
     "at": "s4",
     "text": "66 − 3 = 63",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Two digits can't both reach 10",
     "kind": "note"
    }
   ],
   "from": "s1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Keep the overflow splits → 10 isn't a digit",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Worry about leading zeros → 019 is just 19",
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
      "s": "How many positive integers less than 1000",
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
      "s": "have digits that add up to 5?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       95,
       300
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       150,
       300
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       205,
       300
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       260,
       300
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       315,
       300
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       370,
       300
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       425,
       300
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       360
      ],
      "s": "→ 1 3 1  (131)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       430
      ],
      "s": "C(7, 2) = 21",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       510
      ],
      "s": "no overflow (5 < 10)",
      "size": 32,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       600
      ],
      "s": "21",
      "size": 48,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Digit sum 5, below 1000?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "5 stars + 2 bars: C(7, 2) = 21"
    },
    {
     "at": "ans2",
     "text": "No overflow → 21",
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
     "text": "Pad with zeros · stars and bars · remove overflow",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
