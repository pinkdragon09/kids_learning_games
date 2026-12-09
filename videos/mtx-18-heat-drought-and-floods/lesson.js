window.LESSON = {
 "title": "Heat Index, Drought and Floods: Too Hot, Too Wet",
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
     "text": "Heat, drought and floods: deadly and quiet",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "94 °F with 55% humidity: how hot does it feel? How dangerous?",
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
     "text": "Row meets column on the heat index chart · then match a danger level",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Too hot, too dry, too wet",
   "diagram": {
    "w": 900,
    "h": 500,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        420
       ],
       [
        840,
        420
       ]
      ],
      "color": "#5f5a70",
      "w": 4
     },
     {
      "k": "label",
      "at": [
       460,
       470
      ],
      "s": "time after heavy rain →",
      "size": 26,
      "color": "#5f5a70",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       80,
       120
      ],
      "w": 120,
      "h": 60,
      "text": "flash",
      "fill": "#d9384a",
      "size": 26,
      "tc": "#fff",
      "stroke": false,
      "r": 8
     },
     {
      "k": "label",
      "at": [
       220,
       150
      ],
      "s": "hours",
      "size": 26,
      "color": "#d9384a",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       80,
       220
      ],
      "w": 560,
      "h": 60,
      "text": "river",
      "fill": "#3b6fd8",
      "size": 26,
      "tc": "#fff",
      "stroke": false,
      "r": 8
     },
     {
      "k": "label",
      "at": [
       660,
       250
      ],
      "s": "days",
      "size": 26,
      "color": "#3b6fd8",
      "align": "left"
     },
     {
      "k": "rect",
      "at": [
       80,
       320
      ],
      "w": 200,
      "h": 60,
      "text": "urban",
      "fill": "#8a8598",
      "size": 26,
      "tc": "#fff",
      "stroke": false,
      "r": 8
     },
     {
      "k": "label",
      "at": [
       300,
       350
      ],
      "s": "pavement can't soak it up",
      "size": 24,
      "color": "#5f5a70",
      "align": "left"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Humid air slows sweating → heat index ('feels like')",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Heat wave: unusually hot days · drought: too little rain for a long time",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Floods: flash (hours) · river (days) · urban (pavement)",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Heat index (°F), NWS formula",
   "diagram": {
    "w": 900,
    "h": 560,
    "parts": [
     {
      "k": "table",
      "at": [
       60,
       20
      ],
      "cw": 150,
      "ch": 68,
      "rows": [
       [
        "°F \\ RH",
        "45%",
        "50%",
        "55%",
        "60%"
       ],
       [
        "88°F",
        "89",
        "91",
        "93",
        "95"
       ],
       [
        "90°F",
        "93",
        "95",
        "97",
        "100"
       ],
       [
        "92°F",
        "96",
        "99",
        "101",
        "105"
       ],
       [
        "94°F",
        "100",
        "103",
        "106",
        "110"
       ],
       [
        "96°F",
        "104",
        "108",
        "112",
        "116"
       ]
      ],
      "head": true,
      "size": 30,
      "id": "t"
     },
     {
      "k": "ellipse",
      "at": [
       585.0,
       326.0
      ],
      "rx": 67.5,
      "ry": 32.64,
      "stroke": "#b3402e",
      "lw": 7,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       60,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Caution 80–90",
      "fill": "#fdf1c7",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       255,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Extreme caution",
      "fill": "#f8d08a",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       450,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Danger 103–124",
      "fill": "#ef8a5b",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       645,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Extreme 125+",
      "fill": "#c9384a",
      "size": 20,
      "tc": "#fff",
      "stroke": false,
      "r": 8
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Find the 94 °F row",
     "hi": [
      "row4"
     ]
    },
    {
     "at": "s2",
     "text": "Across to 55% → about 106 °F",
     "hi": [
      "row4"
     ]
    },
    {
     "at": "s3",
     "text": "106 is in 103–124 → Danger",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "items": [
    {
     "at": "s4",
     "text": "Dry soil can't cool the air → heat builds (1930s Dust Bowl)",
     "kind": "bullet"
    },
    {
     "at": "s5",
     "text": "Atmospheric river: a long, narrow band of water vapor → days of rain",
     "kind": "bullet"
    },
    {
     "at": "s6",
     "text": "Great Flood of 1993: Mississippi and Missouri rivers flooded for months",
     "kind": "bullet"
    }
   ],
   "from": "s4"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Heat index = air temperature → it's how hot it feels, in the shade",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Flash floods need rain where you are → upstream rain counts",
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
    "h": 560,
    "parts": [
     {
      "k": "table",
      "at": [
       60,
       20
      ],
      "cw": 150,
      "ch": 68,
      "rows": [
       [
        "°F \\ RH",
        "45%",
        "50%",
        "55%",
        "60%"
       ],
       [
        "88°F",
        "89",
        "91",
        "93",
        "95"
       ],
       [
        "90°F",
        "93",
        "95",
        "97",
        "100"
       ],
       [
        "92°F",
        "96",
        "99",
        "101",
        "105"
       ],
       [
        "94°F",
        "100",
        "103",
        "106",
        "110"
       ],
       [
        "96°F",
        "104",
        "108",
        "112",
        "116"
       ]
      ],
      "head": true,
      "size": 30,
      "id": "t"
     },
     {
      "k": "ellipse",
      "at": [
       735.0,
       190.0
      ],
      "rx": 67.5,
      "ry": 32.64,
      "stroke": "#b3402e",
      "lw": 7,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       60,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Caution 80–90",
      "fill": "#fdf1c7",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       255,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Extreme caution",
      "fill": "#f8d08a",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       450,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Danger 103–124",
      "fill": "#ef8a5b",
      "size": 20,
      "tc": "#2a2440",
      "stroke": false,
      "r": 8
     },
     {
      "k": "rect",
      "at": [
       645,
       470
      ],
      "w": 190,
      "h": 56,
      "text": "Extreme 125+",
      "fill": "#c9384a",
      "size": 20,
      "tc": "#fff",
      "stroke": false,
      "r": 8
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "90 °F with 60% humidity: heat index and level?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Row 90 °F, column 60% → about 100 °F",
     "hi": [
      "row2"
     ]
    },
    {
     "at": "ans2",
     "text": "Extreme caution",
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
     "text": "Humidity → feels hotter · drought feeds heat · atmospheric rivers flood · flash floods rise in hours",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
