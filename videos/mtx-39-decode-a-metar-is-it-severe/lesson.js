window.LESSON = {
 "title": "Is It Severe? Decode a Thunderstorm METAR",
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
     "text": "One airport report: was the storm severe?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Decode a thunderstorm METAR, group by group",
     "kind": "note"
    },
    {
     "at": "q2",
     "text": "Does it meet the NWS severe criteria?",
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
     "text": "Decode left to right · compare wind and hail with the criteria",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Reading a METAR",
   "diagram": {
    "w": 900,
    "h": 560,
    "parts": [
     {
      "k": "table",
      "at": [
       60,
       10
      ],
      "cw": 380,
      "ch": 60,
      "rows": [
       [
        "Code",
        "Meaning"
       ],
       [
        "G",
        "gust"
       ],
       [
        "+  /  −",
        "heavy  /  light"
       ],
       [
        "TS · RA · GR",
        "thunderstorm · rain · hail"
       ],
       [
        "RMK",
        "remarks follow"
       ],
       [
        "PK WND",
        "peak wind"
       ],
       [
        "PRESRR",
        "pressure rising rapidly"
       ]
      ],
      "head": true,
      "size": 26
     },
     {
      "k": "label",
      "at": [
       450,
       500
      ],
      "s": "Severe: gust ≥ 50 kt (58 mph) · hail ≥ 1 in · tornado",
      "size": 28,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Order: station · time · wind · visibility · weather · clouds · temp · pressure",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "G gust · + heavy · TS thunderstorm · GR hail · RMK remarks",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Severe: gust ≥ 50 kt · hail ≥ 1 in · tornado",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Decode the report",
   "diagram": {
    "w": 900,
    "h": 640,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 120.2,
      "h": 48,
      "text": "METAR",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       152.2,
       20
      ],
      "w": 100.96,
      "h": 48,
      "text": "KZZA",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       265.15999999999997,
       20
      ],
      "w": 158.68,
      "h": 48,
      "text": "152153Z",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       435.84,
       20
      ],
      "w": 216.4,
      "h": 48,
      "text": "27038G62KT",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       435.84,
       20
      ],
      "w": 216.4,
      "h": 48,
      "text": "27038G62KT",
      "fill": "#fde7b0",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       664.24,
       20
      ],
      "w": 81.72,
      "h": 48,
      "text": "1SM",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       80
      ],
      "w": 158.68,
      "h": 48,
      "text": "+TSRAGR",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       80
      ],
      "w": 158.68,
      "h": 48,
      "text": "+TSRAGR",
      "fill": "#fde7b0",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       190.68,
       80
      ],
      "w": 177.92,
      "h": 48,
      "text": "BKN015CB",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       380.6,
       80
      ],
      "w": 120.2,
      "h": 48,
      "text": "24/19",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       512.8,
       80
      ],
      "w": 120.2,
      "h": 48,
      "text": "A2981",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       645.0,
       80
      ],
      "w": 81.72,
      "h": 48,
      "text": "RMK",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 351.08,
      "h": 48,
      "text": "PK WND 27064/2147",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 351.08,
      "h": 48,
      "text": "PK WND 27064/2147",
      "fill": "#f8c9c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       383.08,
       140
      ],
      "w": 139.44,
      "h": 48,
      "text": "PRESRR",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       383.08,
       140
      ],
      "w": 139.44,
      "h": 48,
      "text": "PRESRR",
      "fill": "#f8c9c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       534.52,
       140
      ],
      "w": 177.92,
      "h": 48,
      "text": "GR 1 1/4",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       534.52,
       140
      ],
      "w": 177.92,
      "h": 48,
      "text": "GR 1 1/4",
      "fill": "#f8c9c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       450,
       270
      ],
      "s": "wind 270° (west) · 38 kt · gusts 62 kt",
      "size": 28,
      "color": "#2a2440",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       450,
       320
      ],
      "s": "+ heavy · TS thunderstorm · RA rain · GR hail",
      "size": 28,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       370
      ],
      "s": "peak wind 64 kt at 21:47 · pressure rising rapidly · hail 1¼ in",
      "size": 26,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       450,
       450
      ],
      "s": "64 kt ≥ 50 kt  ✓      1¼ in ≥ 1 in  ✓",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     },
     {
      "k": "label",
      "at": [
       450,
       510
      ],
      "s": "SEVERE",
      "size": 44,
      "color": "#b3402e",
      "align": "center",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "27038G62KT → west at 38 kt, gusts 62"
    },
    {
     "at": "s2",
     "text": "+TSRAGR → heavy thunderstorm, rain, hail"
    },
    {
     "at": "s3",
     "text": "Remarks: peak wind 64 kt · hail 1¼ in"
    },
    {
     "at": "s4",
     "text": "PRESRR → the gust front arrived"
    },
    {
     "at": "s5",
     "text": "64 ≥ 50 and 1¼ ≥ 1 → severe",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Mixing knots and mph → 50 kt ≈ 58 mph",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Skipping the remarks → peak wind and hail size hide there",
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
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       20
      ],
      "w": 120.2,
      "h": 48,
      "text": "METAR",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       152.2,
       20
      ],
      "w": 100.96,
      "h": 48,
      "text": "KZZA",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       265.15999999999997,
       20
      ],
      "w": 158.68,
      "h": 48,
      "text": "160022Z",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       435.84,
       20
      ],
      "w": 216.4,
      "h": 48,
      "text": "22032G48KT",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       664.24,
       20
      ],
      "w": 81.72,
      "h": 48,
      "text": "3SM",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       80
      ],
      "w": 139.44,
      "h": 48,
      "text": "TSRAGR",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       171.44,
       80
      ],
      "w": 177.92,
      "h": 48,
      "text": "BKN030CB",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       361.36,
       80
      ],
      "w": 120.2,
      "h": 48,
      "text": "26/21",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       493.56,
       80
      ],
      "w": 120.2,
      "h": 48,
      "text": "A2990",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       625.76,
       80
      ],
      "w": 81.72,
      "h": 48,
      "text": "RMK",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 351.08,
      "h": 48,
      "text": "PK WND 22049/0011",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       20,
       140
      ],
      "w": 351.08,
      "h": 48,
      "text": "PK WND 22049/0011",
      "fill": "#d6eedb",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       383.08,
       140
      ],
      "w": 139.44,
      "h": 48,
      "text": "GR 3/4",
      "fill": "#ffffff",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#5f5a70",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       383.08,
       140
      ],
      "w": 139.44,
      "h": 48,
      "text": "GR 3/4",
      "fill": "#d6eedb",
      "size": 26,
      "tc": "#2a2440",
      "stroke": "#2a2440",
      "r": 6,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       300
      ],
      "s": "49 kt < 50 kt · ¾ in < 1 in",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       370
      ],
      "s": "not severe",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Gusts 48 kt · peak 49 kt · hail ¾ in: severe?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "49 < 50 kt · ¾ < 1 in"
    },
    {
     "at": "ans2",
     "text": "Close, but not severe",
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
     "text": "Decode in order · read the remarks · test wind and hail",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
