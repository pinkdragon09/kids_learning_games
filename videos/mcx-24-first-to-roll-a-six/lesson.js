window.LESSON = {
 "title": "First to Roll a Six: The Game Restarts",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 24",
 "cover": true,
 "badge": "TOOL: Infinite repeat",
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
      "h": 240,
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
      "s": "SPRINT · PROBLEM 24",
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
      "s": "You and a friend take turns rolling a fair die,",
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
      "s": "and you go first. The first to roll a 6 wins.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "What is the probability that you win?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       202
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       330
      ],
      "s": "🎲 you → friend → you → …",
      "size": 40,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       430
      ],
      "s": "first 6 wins",
      "size": 34,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       560
      ],
      "s": "your chance = ?",
      "size": 56,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Take turns, first 6 wins: your chance?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "After two misses, it restarts",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: infinite repeat",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "The restart loop",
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
      "h": 240,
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
      "s": "SPRINT · PROBLEM 24",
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
      "s": "You and a friend take turns rolling a fair die,",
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
      "s": "and you go first. The first to roll a 6 wins.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "What is the probability that you win?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       202
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       70,
       350
      ],
      "w": 200,
      "h": 70,
      "text": "you roll",
      "fill": "#ffffff",
      "size": 30,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       390,
       350
      ],
      "w": 200,
      "h": 70,
      "text": "friend rolls",
      "fill": "#ffffff",
      "size": 30,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12,
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       270,
       385
      ],
      "b": [
       390,
       385
      ],
      "color": "#5f5a70",
      "label": "5/6",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       50.0,
       483.0
      ],
      "w": 240,
      "h": 54,
      "text": "6: you win (1/6)",
      "fill": "#1a7f4b",
      "size": 24,
      "tc": "#ffffff",
      "stroke": false,
      "r": 27.0,
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       170,
       420
      ],
      "b": [
       170,
       490
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       355.0,
       483.0
      ],
      "w": 270,
      "h": 54,
      "text": "6: friend wins (1/6)",
      "fill": "#b3402e",
      "size": 24,
      "tc": "#ffffff",
      "stroke": false,
      "r": 27.0,
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       490,
       420
      ],
      "b": [
       490,
       490
      ],
      "color": "#b3402e",
      "label": null,
      "show": 1
     },
     {
      "k": "curve",
      "pts": [
       [
        590,
        385
       ],
       [
        700,
        385
       ],
       [
        700,
        300
       ],
       [
        170,
        300
       ],
       [
        170,
        350
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       735,
       340
      ],
      "s": "5/6",
      "size": 26,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       440,
       275
      ],
      "s": "both miss → restart",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       620
      ],
      "s": "p = 1/6 + (25/36)p",
      "size": 40,
      "color": "#2a2440",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Your chance: p",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Win at once: 1/6",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Both miss (5/6 × 5/6) → back to the start",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "One equation",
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
      "h": 240,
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
      "s": "SPRINT · PROBLEM 24",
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
      "s": "You and a friend take turns rolling a fair die,",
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
      "s": "and you go first. The first to roll a 6 wins.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       158
      ],
      "s": "What is the probability that you win?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       202
      ],
      "s": "Express your answer as a common fraction.",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       70,
       350
      ],
      "w": 200,
      "h": 70,
      "text": "you roll",
      "fill": "#ffffff",
      "size": 30,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12
     },
     {
      "k": "rect",
      "at": [
       390,
       350
      ],
      "w": 200,
      "h": 70,
      "text": "friend rolls",
      "fill": "#ffffff",
      "size": 30,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 12
     },
     {
      "k": "arrow",
      "a": [
       270,
       385
      ],
      "b": [
       390,
       385
      ],
      "color": "#5f5a70",
      "label": "5/6"
     },
     {
      "k": "rect",
      "at": [
       50.0,
       483.0
      ],
      "w": 240,
      "h": 54,
      "text": "6: you win (1/6)",
      "fill": "#1a7f4b",
      "size": 24,
      "tc": "#ffffff",
      "stroke": false,
      "r": 27.0
     },
     {
      "k": "arrow",
      "a": [
       170,
       420
      ],
      "b": [
       170,
       490
      ],
      "color": "#1a7f4b",
      "label": null
     },
     {
      "k": "rect",
      "at": [
       355.0,
       483.0
      ],
      "w": 270,
      "h": 54,
      "text": "6: friend wins (1/6)",
      "fill": "#b3402e",
      "size": 24,
      "tc": "#ffffff",
      "stroke": false,
      "r": 27.0
     },
     {
      "k": "arrow",
      "a": [
       490,
       420
      ],
      "b": [
       490,
       490
      ],
      "color": "#b3402e",
      "label": null
     },
     {
      "k": "curve",
      "pts": [
       [
        590,
        385
       ],
       [
        700,
        385
       ],
       [
        700,
        300
       ],
       [
        170,
        300
       ],
       [
        170,
        350
       ]
      ],
      "color": "#6b3fc4",
      "w": 5,
      "dash": null,
      "grow": null
     },
     {
      "k": "label",
      "at": [
       735,
       340
      ],
      "s": "5/6",
      "size": 26,
      "color": "#6b3fc4",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       440,
       275
      ],
      "s": "both miss → restart",
      "size": 26,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       620
      ],
      "s": "p = 1/6 + (25/36)p",
      "size": 40,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       700
      ],
      "s": "(11/36)p = 1/6 → p = 6/11",
      "size": 38,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "p = 1/6 + (25/36)p"
    },
    {
     "at": "s2",
     "text": "(11/36)p = 1/6"
    },
    {
     "at": "s3",
     "text": "p = 6/11",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "Friend: 5/11 · total 11/11 ✓",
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
     "text": "✗ 1/2 → going first helps",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 1/6 → that's only the first roll",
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
      "s": "Same game with a fair coin: you flip first, and the",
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
      "s": "first to flip heads wins. What is your probability?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       300
      ],
      "s": "p = 1/2 + (1/4)p",
      "size": 42,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       390
      ],
      "s": "(3/4)p = 1/2",
      "size": 40,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       500
      ],
      "s": "p = 2/3",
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
     "text": "Coin version: your chance?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "p = 1/2 + (1/4)p → (3/4)p = 1/2"
    },
    {
     "at": "ans2",
     "text": "2/3",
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
     "text": "Name p · find the restart · one equation · solve",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
