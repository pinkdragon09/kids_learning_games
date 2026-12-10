window.LESSON = {
 "title": "Digit Sum 10",
 "tag": "SPRINT  ·  STARS AND BARS, MINUS OVERFLOW",
 "portrait": true,
 "cover": true,
 "cta": {
  "top": "More free practice",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "section": "CAN YOU SOLVE IT?",
   "diagram": {
    "w": 900,
    "h": 890,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 280,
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
       100
      ],
      "s": "How many positive integers",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       162
      ],
      "s": "less than 1000 have digits",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       224
      ],
      "s": "that add up to 10?",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       450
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
       550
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
       690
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
     "text": "Digit sum 10, below 1000?",
     "kind": "bullet"
    },
    {
     "at": "plan",
     "text": "Stars and bars, minus overflow",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STARS AND BARS",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 890,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 280,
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
       100
      ],
      "s": "How many positive integers",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       162
      ],
      "s": "less than 1000 have digits",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       224
      ],
      "s": "that add up to 10?",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       95,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       150,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       205,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       260,
       420
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       315,
       420
      ],
      "s": "|",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       370,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       425,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       480,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       535,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       590,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       645,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       700,
       420
      ],
      "s": "★",
      "size": 40,
      "color": "#f2b705",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       480
      ],
      "s": "→ 3 0 7  (307)",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       560
      ],
      "s": "C(12, 2) = 66",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       640
      ],
      "s": "overflow splits = ?",
      "size": 34,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       60.0,
       694.0
      ],
      "w": 220,
      "h": 52,
      "text": "10 | 0 | 0",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 4
     },
     {
      "k": "curve",
      "pts": [
       [
        70,
        738
       ],
       [
        270,
        702
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 4
     },
     {
      "k": "rect",
      "at": [
       340.0,
       694.0
      ],
      "w": 220,
      "h": 52,
      "text": "0 | 10 | 0",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 4
     },
     {
      "k": "curve",
      "pts": [
       [
        350,
        738
       ],
       [
        550,
        702
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 4
     },
     {
      "k": "rect",
      "at": [
       620.0,
       694.0
      ],
      "w": 220,
      "h": 52,
      "text": "0 | 0 | 10",
      "fill": "#ece6f5",
      "size": 28,
      "tc": "#2a2440",
      "stroke": false,
      "r": 26.0,
      "show": 4
     },
     {
      "k": "curve",
      "pts": [
       [
        630,
        738
       ],
       [
        830,
        702
       ]
      ],
      "color": "#b3402e",
      "w": 5,
      "dash": null,
      "grow": null,
      "show": 4
     },
     {
      "k": "label",
      "at": [
       40,
       820
      ],
      "s": "66 − 3 = 63",
      "size": 44,
      "color": "#1a7f4b",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Pad · 10 stars, 2 bars"
    },
    {
     "at": "s2",
     "text": "C(12, 2) = 66"
    },
    {
     "at": "s3",
     "text": "Remove digit-10 splits"
    },
    {
     "at": "pause",
     "text": "Pause: how many?",
     "kind": "bullet"
    },
    {
     "at": "answer",
     "text": "63!",
     "kind": "answer"
    }
   ],
   "from": "s1"
  }
 ]
};
