window.LESSON = {
 "title": "The Remainder Riddle: LCM Plus One",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 3",
 "cover": true,
 "badge": "TOOL: LCM plus one",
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
      "s": "SPRINT · PROBLEM 3",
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
      "s": "Least positive n: remainder 1 when divided by",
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
      "s": "2, 3, 4, 5 or 6, and n is divisible by 7.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       420
      ],
      "s": "n = ?",
      "size": 90,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Remainder 1 for 2, 3, 4, 5, 6 · divisible by 7",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Least positive n?",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: LCM plus one",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Subtract the remainder",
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
      "s": "SPRINT · PROBLEM 3",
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
      "s": "Least positive n: remainder 1 when divided by",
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
      "s": "2, 3, 4, 5 or 6, and n is divisible by 7.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       240
      ],
      "s": "n leaves remainder 1",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       320
      ],
      "s": "→ n − 1 divides evenly",
      "size": 38,
      "color": "#6b3fc4",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       420
      ],
      "s": "n − 1 = multiple of LCM(2, 3, 4, 5, 6)",
      "size": 32,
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
      "s": "LCM: highest power of each prime",
      "size": 32,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "n − 1 divides evenly",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "n − 1 is a multiple of the LCM",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "LCM: highest power of each prime",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "LCM, then candidates",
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
      "s": "SPRINT · PROBLEM 3",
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
      "s": "Least positive n: remainder 1 when divided by",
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
      "s": "2, 3, 4, 5 or 6, and n is divisible by 7.",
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
      "s": "LCM = 2² × 3 × 5",
      "size": 40,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       280
      ],
      "s": "= 60",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       40,
       330
      ],
      "w": 150,
      "h": 76,
      "text": "61",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       115,
       450
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 3
     },
     {
      "k": "rect",
      "at": [
       210,
       330
      ],
      "w": 150,
      "h": 76,
      "text": "121",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       285,
       450
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 3
     },
     {
      "k": "rect",
      "at": [
       380,
       330
      ],
      "w": 150,
      "h": 76,
      "text": "181",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       455,
       450
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     },
     {
      "k": "rect",
      "at": [
       550,
       330
      ],
      "w": 150,
      "h": 76,
      "text": "241",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       625,
       450
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     },
     {
      "k": "rect",
      "at": [
       720,
       330
      ],
      "w": 150,
      "h": 76,
      "text": "301",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       795,
       450
      ],
      "s": "✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 5
     },
     {
      "k": "label",
      "at": [
       40,
       540
      ],
      "s": "301 = 7 × 43",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 5
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "4 = 2² · 3 · 5 · (6 covered)"
    },
    {
     "at": "s2",
     "text": "LCM = 60"
    },
    {
     "at": "s3",
     "text": "n = 61, 121, 181, …"
    },
    {
     "at": "s4",
     "text": "61 ✗ · 121 = 11 × 11 ✗"
    },
    {
     "at": "s5",
     "text": "181 ✗ · 241 ✗"
    },
    {
     "at": "s6",
     "text": "301 = 7 × 43 ✓",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Why it's the least",
   "items": [
    {
     "at": "why",
     "text": "Candidates tested in order → 301 is the least",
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
     "text": "✗ 2 × 3 × 4 × 5 × 6 = 720 → a multiple, not the least",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Forget the + 1 → 60 leaves remainder 0",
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
      "s": "Least positive n: remainder 2 when divided by",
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
      "s": "3, 4 or 5, and n is divisible by 7.",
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
      "s": "n − 2 = multiple of 60",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       40,
       300
      ],
      "w": 150,
      "h": 76,
      "text": "62",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       115,
       420
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       210,
       300
      ],
      "w": 150,
      "h": 76,
      "text": "122",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       285,
       420
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       380,
       300
      ],
      "w": 150,
      "h": 76,
      "text": "182",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       455,
       420
      ],
      "s": "✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       510
      ],
      "s": "182 = 7 × 26",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Remainder 2 for 3, 4, 5 · divisible by 7 · least n?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "n − 2 = 60k → 62, 122, 182"
    },
    {
     "at": "ans2",
     "text": "182 = 7 × 26",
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
     "text": "Subtract the remainder · LCM · list candidates · test the extra condition",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
