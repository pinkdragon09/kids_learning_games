window.LESSON = {
 "title": "Decoding a METAR, Step by Step",
 "tag": "METEOROLOGY  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Meteorology",
  "big": "STORM SPOTTER ACADEMY",
  "sub": "Free weather training game · no sign-up"
 },
 "scenes": [
  {
   "section": "WHAT WE'LL LEARN",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       179.0,
       30
      ],
      "w": 188,
      "h": 92,
      "text": "KXYZ",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g0"
     },
     {
      "k": "rect",
      "at": [
       385.0,
       30
      ],
      "w": 296,
      "h": 92,
      "text": "121853Z",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g1"
     },
     {
      "k": "rect",
      "at": [
       125.0,
       150
      ],
      "w": 404,
      "h": 92,
      "text": "31015G25KT",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g2"
     },
     {
      "k": "rect",
      "at": [
       547.0,
       150
      ],
      "w": 188,
      "h": 92,
      "text": "10SM",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g3"
     },
     {
      "k": "rect",
      "at": [
       22.0,
       270
      ],
      "w": 260,
      "h": 92,
      "text": "BKN035",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g4"
     },
     {
      "k": "rect",
      "at": [
       300.0,
       270
      ],
      "w": 296,
      "h": 92,
      "text": "M02/M08",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g5"
     },
     {
      "k": "rect",
      "at": [
       614.0,
       270
      ],
      "w": 224,
      "h": 92,
      "text": "A3012",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g6"
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "hook",
     "text": "A weather report in code: the METAR",
     "kind": "bullet"
    },
    {
     "at": "goal",
     "text": "Station · time · wind · visibility · clouds · temperature · pressure",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "items": [
    {
     "at": "k1",
     "text": "Routine airport weather report, usually every hour",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Groups always come in the SAME order",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY IDEAS",
   "head": "Cloud cover codes",
   "diagram": {
    "w": 860,
    "h": 400,
    "parts": [
     {
      "k": "table",
      "at": [
       130,
       30
      ],
      "cw": 300,
      "ch": 76,
      "head": true,
      "size": 34,
      "rows": [
       [
        "code",
        "sky covered"
       ],
       [
        "FEW",
        "1–2 eighths"
       ],
       [
        "SCT",
        "3–4 eighths"
       ],
       [
        "BKN",
        "5–7 eighths"
       ],
       [
        "OVC",
        "all 8 eighths"
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "FEW · SCT (scattered) · BKN (broken) · OVC (overcast)",
     "kind": "good"
    }
   ],
   "from": "k3"
  },
  {
   "section": "STEP BY STEP",
   "head": "Station, time, wind",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       179.0,
       30
      ],
      "w": 188,
      "h": 92,
      "text": "KXYZ",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g0"
     },
     {
      "k": "rect",
      "at": [
       385.0,
       30
      ],
      "w": 296,
      "h": 92,
      "text": "121853Z",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g1"
     },
     {
      "k": "rect",
      "at": [
       125.0,
       150
      ],
      "w": 404,
      "h": 92,
      "text": "31015G25KT",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g2"
     },
     {
      "k": "rect",
      "at": [
       547.0,
       150
      ],
      "w": 188,
      "h": 92,
      "text": "10SM",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g3"
     },
     {
      "k": "rect",
      "at": [
       22.0,
       270
      ],
      "w": 260,
      "h": 92,
      "text": "BKN035",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g4"
     },
     {
      "k": "rect",
      "at": [
       300.0,
       270
      ],
      "w": 296,
      "h": 92,
      "text": "M02/M08",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g5"
     },
     {
      "k": "rect",
      "at": [
       614.0,
       270
      ],
      "w": 224,
      "h": 92,
      "text": "A3012",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g6"
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "s1",
     "text": "KXYZ = station · K = lower 48 states",
     "hi": [
      "g0"
     ]
    },
    {
     "at": "s2",
     "text": "12th day, 18:53 universal time (Z)",
     "hi": [
      "g1"
     ]
    },
    {
     "at": "s3",
     "text": "Wind FROM 310° at 15 knots, gusts (G) to 25",
     "hi": [
      "g2"
     ]
    }
   ],
   "from": "s1"
  },
  {
   "section": "STEP BY STEP",
   "head": "Visibility, clouds, temperature, pressure",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       179.0,
       30
      ],
      "w": 188,
      "h": 92,
      "text": "KXYZ",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g0"
     },
     {
      "k": "rect",
      "at": [
       385.0,
       30
      ],
      "w": 296,
      "h": 92,
      "text": "121853Z",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g1"
     },
     {
      "k": "rect",
      "at": [
       125.0,
       150
      ],
      "w": 404,
      "h": 92,
      "text": "31015G25KT",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g2"
     },
     {
      "k": "rect",
      "at": [
       547.0,
       150
      ],
      "w": 188,
      "h": 92,
      "text": "10SM",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g3"
     },
     {
      "k": "rect",
      "at": [
       22.0,
       270
      ],
      "w": 260,
      "h": 92,
      "text": "BKN035",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g4"
     },
     {
      "k": "rect",
      "at": [
       300.0,
       270
      ],
      "w": 296,
      "h": 92,
      "text": "M02/M08",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g5"
     },
     {
      "k": "rect",
      "at": [
       614.0,
       270
      ],
      "w": 224,
      "h": 92,
      "text": "A3012",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g6"
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "s4",
     "text": "10SM = 10 statute miles",
     "hi": [
      "g3"
     ]
    },
    {
     "at": "s5",
     "text": "BKN035 = broken at 3500 ft",
     "hi": [
      "g4"
     ]
    },
    {
     "at": "s6",
     "text": "M = minus → −2 °C, dew point −8 °C",
     "hi": [
      "g5"
     ]
    },
    {
     "at": "s7",
     "text": "A3012 = 30.12 inches of mercury",
     "hi": [
      "g6"
     ]
    }
   ],
   "from": "s4"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why",
     "text": "Short, fixed order → fast to read for pilots and computers, in any language",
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
     "text": "✗ Wind direction = where it goes   ✓ where it comes FROM",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ BKN035 = 35 ft   ✓ add two zeros: 3500 ft",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "rect",
      "at": [
       22.0,
       30
      ],
      "w": 188,
      "h": 92,
      "text": "KXYZ",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g0"
     },
     {
      "k": "rect",
      "at": [
       228.0,
       30
      ],
      "w": 296,
      "h": 92,
      "text": "151751Z",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g1"
     },
     {
      "k": "rect",
      "at": [
       542.0,
       30
      ],
      "w": 296,
      "h": 92,
      "text": "18008KT",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g2"
     },
     {
      "k": "rect",
      "at": [
       27.0,
       150
      ],
      "w": 152,
      "h": 92,
      "text": "3SM",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g3"
     },
     {
      "k": "rect",
      "at": [
       197.0,
       150
      ],
      "w": 116,
      "h": 92,
      "text": "RA",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g4"
     },
     {
      "k": "rect",
      "at": [
       331.0,
       150
      ],
      "w": 260,
      "h": 92,
      "text": "OVC012",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g5"
     },
     {
      "k": "rect",
      "at": [
       609.0,
       150
      ],
      "w": 224,
      "h": 92,
      "text": "12/11",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g6"
     },
     {
      "k": "rect",
      "at": [
       318.0,
       270
      ],
      "w": 224,
      "h": 92,
      "text": "A2985",
      "fill": "#ece4fb",
      "size": 44,
      "tc": "#6b3fc4",
      "id": "g7"
     }
    ]
   },
   "wide": true,
   "pauseAt": [
    1650,
    300
   ],
   "items": [
    {
     "at": "try",
     "text": "Decode the wind, visibility, weather, clouds and temperature",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "From the south (180°) at 8 kt · 3 miles · RA = rain"
    },
    {
     "at": "ans2",
     "text": "Overcast at 1200 ft · 12 °C, dew point 11 °C (nearly saturated)",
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
     "text": "Station · time · wind · visibility · weather · clouds · T/dew point · pressure",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "from": "cta",
   "items": []
  }
 ]
};
