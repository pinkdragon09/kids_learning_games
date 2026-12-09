window.LESSON = {
 "title": "Is It a Blizzard? Winter's Worst Storms",
 "tag": "METEOROLOGY  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Meteorology",
  "big": "STORM SPOTTER ACADEMY",
  "sub": "Free weather training game · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "items": [
    {
     "at": "hook",
     "text": "Not every big snowstorm is a blizzard",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "An hourly log: wind speed and visibility",
     "kind": "note"
    },
    {
     "at": "q2",
     "text": "Did this town have a blizzard?",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "items": [
    {
     "at": "strat1",
     "text": "Check each hour against both rules · look for 3 hours in a row",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "items": [
    {
     "at": "k1",
     "text": "Blizzard: wind 35 mph or more + falling or blowing snow, visibility under ¼ mile",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "… for 3 hours or more · temperature and snow amount don't matter",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Also: nor'easters · lake-effect snow · ice storms",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Check every hour",
   "wide": true,
   "diagram": {
    "w": 1100,
    "h": 420,
    "parts": [
     {
      "k": "table",
      "at": [
       80,
       20
      ],
      "cw": 300,
      "ch": 66,
      "rows": [
       [
        "Hour",
        "Wind (mph)",
        "Visibility (mi)"
       ],
       [
        "12–1 PM",
        "36",
        "½"
       ],
       [
        "1–2 PM",
        "37",
        "⅛"
       ],
       [
        "2–3 PM",
        "41",
        "⅛"
       ],
       [
        "3–4 PM",
        "39",
        "⅛"
       ],
       [
        "4–5 PM",
        "33",
        "⅛"
       ]
      ],
      "head": true,
      "size": 30,
      "id": "t"
     },
     {
      "k": "label",
      "at": [
       1020,
       119
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       1020,
       185
      ],
      "s": "✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       1020,
       251
      ],
      "s": "✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       1020,
       317
      ],
      "s": "✓",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       1020,
       383
      ],
      "s": "✗",
      "size": 40,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       70,
       148
      ],
      "w": 1000,
      "h": 206,
      "text": null,
      "fill": "rgba(26,127,75,.10)",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 10,
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "12–1: wind OK, visibility ½ mi ✗",
     "hi": [
      "row1"
     ]
    },
    {
     "at": "s2",
     "text": "1–4: 37, 41, 39 mph · ⅛ mi ✓✓✓",
     "hi": [
      "row2",
      "row3",
      "row4"
     ]
    },
    {
     "at": "s3",
     "text": "4–5: wind 33 ✗",
     "hi": [
      "row5"
     ]
    },
    {
     "at": "s4",
     "text": "3 hours in a row → blizzard",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Winter's other worst storms",
   "diagram": {
    "w": 900,
    "h": 600,
    "parts": [
     {
      "k": "ellipse",
      "at": [
       380,
       300
      ],
      "rx": 260,
      "ry": 110,
      "stroke": "#3b6fd8",
      "lw": 6,
      "show": 2
     },
     {
      "k": "poly",
      "pts": [
       [
        140,
        300
       ],
       [
        200,
        220
       ],
       [
        560,
        200
       ],
       [
        640,
        300
       ],
       [
        560,
        390
       ],
       [
        200,
        385
       ]
      ],
      "color": "#bcd8f2",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       60,
       300
      ],
      "b": [
       700,
       300
      ],
      "color": "#5f5a70",
      "label": "cold wind",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       380,
       430
      ],
      "s": "fetch: path over water",
      "size": 26,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       740,
       250
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       780,
       250
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       820,
       250
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       740,
       295
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       780,
       295
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       820,
       295
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       740,
       340
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       780,
       340
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       820,
       340
      ],
      "s": "❄",
      "size": 34,
      "color": "#3b6fd8",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       780,
       420
      ],
      "s": "heavy snow downwind",
      "size": 24,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       450,
       540
      ],
      "s": "ice storm: freezing rain coats everything",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s5",
     "text": "Nor'easter: East Coast storm, NE winds"
    },
    {
     "at": "s5b",
     "text": "March 1993: the Storm of the Century"
    },
    {
     "at": "s6",
     "text": "Lake-effect snow: longer fetch → more snow downwind"
    },
    {
     "at": "s7",
     "text": "Ice storm: ¼ inch of ice snaps branches and power lines"
    }
   ],
   "from": "s5"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Any heavy snow is a blizzard → wind and visibility decide",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Adding up scattered hours → 3 hours in a row",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 1000,
    "h": 420,
    "parts": [
     {
      "k": "table",
      "at": [
       0,
       20
      ],
      "cw": 300,
      "ch": 66,
      "rows": [
       [
        "Hour",
        "Wind (mph)",
        "Visibility (mi)"
       ],
       [
        "6–7 AM",
        "40",
        "½"
       ],
       [
        "7–8 AM",
        "43",
        "½"
       ],
       [
        "8–9 AM",
        "44",
        "½"
       ],
       [
        "9–10 AM",
        "41",
        "½"
       ],
       [
        "10–11 AM",
        "40",
        "½"
       ]
      ],
      "head": true,
      "size": 30,
      "id": "t"
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Winds 40+ mph for 5 hours, visibility ½ mile: blizzard?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Wind passes, visibility never under ¼ mile"
    },
    {
     "at": "ans2",
     "text": "Not a blizzard",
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
     "text": "35+ mph · under ¼ mile · 3 hours · fetch → lake-effect · freezing rain → ice storm",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
