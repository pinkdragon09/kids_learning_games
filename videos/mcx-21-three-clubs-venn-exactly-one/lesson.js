window.LESSON = {
 "title": "Three Clubs Venn: Exactly One",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 21",
 "cover": true,
 "badge": "TOOL: Find the middle first",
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
      "s": "SPRINT · PROBLEM 21",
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
      "s": "Of 120 students, 20 are in no club. Band has 50,",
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
      "s": "chorus 45, orchestra 40. Band and chorus share 20,",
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
      "s": "band and orchestra 15, chorus and orchestra 12.",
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
      "s": "How many are in exactly one club?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       380
      ],
      "s": "50 + 45 + 40 = 135 … but only 100 students",
      "size": 32,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       520
      ],
      "s": "exactly one club = ?",
      "size": 52,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Exactly one of three clubs: how many?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Club sizes overlap",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: find the middle first",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Center first",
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
      "s": "SPRINT · PROBLEM 21",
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
      "s": "Of 120 students, 20 are in no club. Band has 50,",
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
      "s": "chorus 45, orchestra 40. Band and chorus share 20,",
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
      "s": "band and orchestra 15, chorus and orchestra 12.",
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
      "s": "How many are in exactly one club?",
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
      "s": "120 − 20 = 100 inside",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       380
      ],
      "s": "50 + 45 + 40 − 20 − 15 − 12 + center",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       450
      ],
      "s": "center known → subtract outward",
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
     "text": "120 − 20 = 100 in at least one club",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Add clubs · subtract pairs · add back the center",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Then each region by subtraction",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Fill from the center out",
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
      "s": "SPRINT · PROBLEM 21",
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
      "s": "Of 120 students, 20 are in no club. Band has 50,",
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
      "s": "chorus 45, orchestra 40. Band and chorus share 20,",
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
      "s": "band and orchestra 15, chorus and orchestra 12.",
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
      "s": "How many are in exactly one club?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       380,
       480
      ],
      "r": 135,
      "fill": "rgba(74,127,224,.15)",
      "text": null,
      "stroke": "#4a7fe0",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       520,
       480
      ],
      "r": 135,
      "fill": "rgba(224,90,79,.15)",
      "text": null,
      "stroke": "#e05a4f",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       450,
       600
      ],
      "r": 135,
      "fill": "rgba(242,183,5,.18)",
      "text": null,
      "stroke": "#f2b705",
      "lw": 4
     },
     {
      "k": "label",
      "at": [
       260,
       340
      ],
      "s": "band 50",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       640,
       340
      ],
      "s": "chorus 45",
      "size": 26,
      "color": "#e05a4f",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       250,
       700
      ],
      "s": "orchestra 40",
      "size": 26,
      "color": "#b58a00",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       525
      ],
      "s": "12",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       410
      ],
      "s": "8",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       370,
       580
      ],
      "s": "3",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       530,
       580
      ],
      "s": "0",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       800,
       710
      ],
      "s": "none: 20",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       310,
       460
      ],
      "s": "27",
      "size": 34,
      "color": "#4a7fe0",
      "align": "center",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       310,
       460
      ],
      "s": "?",
      "size": 34,
      "color": "#4a7fe0",
      "align": "center",
      "show": 2,
      "hide": 3
     },
     {
      "k": "label",
      "at": [
       590,
       460
      ],
      "s": "25",
      "size": 34,
      "color": "#e05a4f",
      "align": "center",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       590,
       460
      ],
      "s": "?",
      "size": 34,
      "color": "#e05a4f",
      "align": "center",
      "show": 2,
      "hide": 4
     },
     {
      "k": "label",
      "at": [
       450,
       680
      ],
      "s": "25",
      "size": 34,
      "color": "#b58a00",
      "align": "center",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       450,
       680
      ],
      "s": "?",
      "size": 34,
      "color": "#b58a00",
      "align": "center",
      "show": 2,
      "hide": 4
     },
     {
      "k": "label",
      "at": [
       40,
       735
      ],
      "s": "27 + 25 + 25 = 77",
      "size": 34,
      "color": "#1a7f4b",
      "align": "left",
      "show": 5
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "135 − 47 = 88"
    },
    {
     "at": "s2",
     "text": "88 + center = 100 → center 12"
    },
    {
     "at": "s3",
     "text": "Pairs only: 8, 3, 0"
    },
    {
     "at": "s4",
     "text": "Band only: 50 − 8 − 3 − 12 = 27"
    },
    {
     "at": "s5",
     "text": "Chorus only 25 · orchestra only 25"
    },
    {
     "at": "s6",
     "text": "27 + 25 + 25 = 77",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "77 + 11 + 12 = 100 ✓",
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
     "text": "✗ Forget the 20 in no club → only 100 inside",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Pair totals as pair-only → subtract the center",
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
      "s": "Same clubs as before: how many students are",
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
      "s": "in exactly two clubs?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       380,
       430
      ],
      "r": 135,
      "fill": "rgba(74,127,224,.15)",
      "text": null,
      "stroke": "#4a7fe0",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       520,
       430
      ],
      "r": 135,
      "fill": "rgba(224,90,79,.15)",
      "text": null,
      "stroke": "#e05a4f",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       450,
       550
      ],
      "r": 135,
      "fill": "rgba(242,183,5,.18)",
      "text": null,
      "stroke": "#f2b705",
      "lw": 4
     },
     {
      "k": "label",
      "at": [
       260,
       290
      ],
      "s": "band 50",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       640,
       290
      ],
      "s": "chorus 45",
      "size": 26,
      "color": "#e05a4f",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       250,
       650
      ],
      "s": "orchestra 40",
      "size": 26,
      "color": "#b58a00",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       475
      ],
      "s": "12",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       360
      ],
      "s": "8",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       370,
       530
      ],
      "s": "3",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       530,
       530
      ],
      "s": "0",
      "size": 30,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       800,
       660
      ],
      "s": "none: 20",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       310,
       410
      ],
      "s": "27",
      "size": 34,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       590,
       410
      ],
      "s": "25",
      "size": 34,
      "color": "#e05a4f",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       630
      ],
      "s": "25",
      "size": 34,
      "color": "#b58a00",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       40,
       720
      ],
      "s": "8 + 3 + 0 = 11",
      "size": 38,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Exactly two clubs?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Pair-only regions: 8, 3, 0"
    },
    {
     "at": "ans2",
     "text": "11",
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
     "text": "Center by inclusion-exclusion · subtract outward · add what you need",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
