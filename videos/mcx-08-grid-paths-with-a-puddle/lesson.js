window.LESSON = {
 "title": "Grid Paths with a Puddle",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 8",
 "cover": true,
 "badge": "TOOL: Count the opposite, then multiply",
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
      "h": 196,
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
      "s": "SPRINT · PROBLEM 8",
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
      "s": "Moving only right or up on a 4 × 4 grid of blocks,",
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
      "s": "how many corner-to-corner paths avoid",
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
      "s": "the center point?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        500,
        690
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        60,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        580
       ],
       [
        500,
        580
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        170,
        690
       ],
       [
        170,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        470
       ],
       [
        500,
        470
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        280,
        690
       ],
       [
        280,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        360
       ],
       [
        500,
        360
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        390,
        690
       ],
       [
        390,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        250
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        500,
        690
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        170,
        690
       ],
       [
        280,
        690
       ],
       [
        280,
        580
       ],
       [
        280,
        470
       ],
       [
        390,
        470
       ],
       [
        390,
        360
       ],
       [
        500,
        360
       ],
       [
        500,
        250
       ]
      ],
      "color": "#6b3fc4",
      "w": 9,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       60,
       690
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       32,
       724
      ],
      "s": "A",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       500,
       250
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       528,
       220
      ],
      "s": "B",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       280,
       470
      ],
      "r": 26,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       720,
       470
      ],
      "s": "puddle",
      "size": 30,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "arrow",
      "a": [
       640,
       470
      ],
      "b": [
       310,
       470
      ],
      "color": "#4a7fe0",
      "label": null
     },
     {
      "k": "label",
      "at": [
       720,
       620
      ],
      "s": "paths = ?",
      "size": 46,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Corner to corner, only right or up · avoid the puddle",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "4 × 4 blocks · avoid the center point",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: count the opposite, then multiply",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "A path is a choice of moves",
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
      "h": 196,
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
      "s": "SPRINT · PROBLEM 8",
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
      "s": "Moving only right or up on a 4 × 4 grid of blocks,",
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
      "s": "how many corner-to-corner paths avoid",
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
      "s": "the center point?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        500,
        690
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        60,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        580
       ],
       [
        500,
        580
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        170,
        690
       ],
       [
        170,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        470
       ],
       [
        500,
        470
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        280,
        690
       ],
       [
        280,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        360
       ],
       [
        500,
        360
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        390,
        690
       ],
       [
        390,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        250
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        500,
        690
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        170,
        690
       ],
       [
        280,
        690
       ],
       [
        280,
        580
       ],
       [
        280,
        470
       ],
       [
        390,
        470
       ],
       [
        390,
        360
       ],
       [
        500,
        360
       ],
       [
        500,
        250
       ]
      ],
      "color": "#6b3fc4",
      "w": 9,
      "dash": null,
      "grow": null,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       60,
       690
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       32,
       724
      ],
      "s": "A",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       500,
       250
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       528,
       220
      ],
      "s": "B",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       560,
       260
      ],
      "s": "R R U U R U R U",
      "size": 30,
      "color": "#6b3fc4",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       340
      ],
      "s": "4 R + 4 U = 8 moves",
      "size": 30,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       420
      ],
      "s": "choose the 4 R's",
      "size": 30,
      "color": "#1a7f4b",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       540
      ],
      "s": "through a point:",
      "size": 28,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       560,
       600
      ],
      "s": "ways in × ways out",
      "size": 30,
      "color": "#6b3fc4",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "4 rights + 4 ups = 8 moves",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Path = which 4 moves go right",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Through a point: ways in × ways out",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "All paths − wet paths",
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
      "h": 196,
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
      "s": "SPRINT · PROBLEM 8",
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
      "s": "Moving only right or up on a 4 × 4 grid of blocks,",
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
      "s": "how many corner-to-corner paths avoid",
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
      "s": "the center point?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        500,
        690
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        60,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        580
       ],
       [
        500,
        580
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        170,
        690
       ],
       [
        170,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        470
       ],
       [
        500,
        470
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        280,
        690
       ],
       [
        280,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        360
       ],
       [
        500,
        360
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        390,
        690
       ],
       [
        390,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        250
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        500,
        690
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       60,
       690
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       32,
       724
      ],
      "s": "A",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       500,
       250
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       528,
       220
      ],
      "s": "B",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       280,
       470
      ],
      "r": 26,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       560,
       260
      ],
      "s": "all: 70",
      "size": 36,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       350
      ],
      "s": "A → puddle: 6",
      "size": 30,
      "color": "#5f5a70",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       420
      ],
      "s": "puddle → B: 6",
      "size": 30,
      "color": "#5f5a70",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       560,
       500
      ],
      "s": "wet: 6 × 6 = 36",
      "size": 32,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       560,
       600
      ],
      "s": "70 − 36 = 34",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "8 × 7 × 6 × 5 ÷ 24 = 70 paths"
    },
    {
     "at": "s2",
     "text": "A → center: 6 ways"
    },
    {
     "at": "s3",
     "text": "Center → B: 6 · wet = 6 × 6 = 36"
    },
    {
     "at": "s4",
     "text": "70 − 36 = 34 dry paths",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Check: add the corners",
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
      "h": 196,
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
      "s": "SPRINT · PROBLEM 8",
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
      "s": "Moving only right or up on a 4 × 4 grid of blocks,",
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
      "s": "how many corner-to-corner paths avoid",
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
      "s": "the center point?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        500,
        690
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        690
       ],
       [
        60,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        580
       ],
       [
        500,
        580
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        170,
        690
       ],
       [
        170,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        470
       ],
       [
        500,
        470
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        280,
        690
       ],
       [
        280,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        360
       ],
       [
        500,
        360
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        390,
        690
       ],
       [
        390,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        60,
        250
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        500,
        690
       ],
       [
        500,
        250
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       60,
       690
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       32,
       724
      ],
      "s": "A",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       500,
       250
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       528,
       220
      ],
      "s": "B",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       280,
       470
      ],
      "r": 26,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "circle",
      "at": [
       60,
       580
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       60,
       470
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       60,
       360
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       60,
       250
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       170,
       690
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       170,
       580
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "2",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       170,
       470
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       170,
       360
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       170,
       250
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       280,
       690
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       280,
       580
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "3",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       280,
       470
      ],
      "r": 24,
      "fill": "#dbe7fb",
      "text": "0",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       280,
       360
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       280,
       250
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       390,
       690
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       390,
       580
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       390,
       470
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "4",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       390,
       360
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "8",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       390,
       250
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "17",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       500,
       690
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "1",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       500,
       580
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "5",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       500,
       470
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "9",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       500,
       360
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "17",
      "stroke": "#5f5a70",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       500,
       250
      ],
      "r": 24,
      "fill": "#ffffff",
      "text": "34",
      "stroke": "#1a7f4b",
      "lw": 3,
      "size": 22,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       300
      ],
      "s": "each point =",
      "size": 30,
      "color": "#5f5a70",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       360
      ],
      "s": "below + left",
      "size": 32,
      "color": "#6b3fc4",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       440
      ],
      "s": "puddle = 0",
      "size": 32,
      "color": "#4a7fe0",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       560,
       560
      ],
      "s": "B = 34 ✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "why",
     "text": "Write paths at each point · add below + left · 0 at the puddle",
     "kind": "bullet"
    },
    {
     "at": "s5",
     "text": "Top corner: 34 · both methods agree",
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
     "text": "✗ 6 + 6 → each first half pairs with every second half: 6 × 6",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Subtract 1 wet path → all 36 must go",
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
      "s": "Same rules on a 3 × 3 grid: how many paths avoid",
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
      "s": "the point 1 right and 1 up from the start?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "curve",
      "pts": [
       [
        80,
        600
       ],
       [
        470,
        600
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        80,
        600
       ],
       [
        80,
        210
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        80,
        470
       ],
       [
        470,
        470
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        210,
        600
       ],
       [
        210,
        210
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        80,
        340
       ],
       [
        470,
        340
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        340,
        600
       ],
       [
        340,
        210
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        80,
        210
       ],
       [
        470,
        210
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "curve",
      "pts": [
       [
        470,
        600
       ],
       [
        470,
        210
       ]
      ],
      "color": "#b9b3c8",
      "w": 4,
      "dash": null,
      "grow": null
     },
     {
      "k": "circle",
      "at": [
       80,
       600
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       52,
       634
      ],
      "s": "A",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       470,
       210
      ],
      "r": 14,
      "fill": "#2a2440",
      "text": null
     },
     {
      "k": "label",
      "at": [
       498,
       180
      ],
      "s": "B",
      "size": 30,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "circle",
      "at": [
       210,
       470
      ],
      "r": 26,
      "fill": "#4a7fe0",
      "text": null
     },
     {
      "k": "label",
      "at": [
       560,
       280
      ],
      "s": "all: 20",
      "size": 34,
      "color": "#2a2440",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       370
      ],
      "s": "wet: 2 × 6 = 12",
      "size": 32,
      "color": "#b3402e",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       560,
       480
      ],
      "s": "20 − 12 = 8",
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
     "text": "3 × 3 grid · avoid the point (1 right, 1 up)",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "All: 20 · through it: 2 × 6 = 12"
    },
    {
     "at": "ans2",
     "text": "20 − 12 = 8",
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
     "text": "All paths: choose the moves · bad point: in × out · subtract",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
