window.LESSON = {
 "title": "Hurricane Track Math: Speed and Landfall Time",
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
     "text": "Two fixes → a landfall estimate",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Noon 24.0°N · 6 PM 25.5°N · same longitude",
     "kind": "note"
    },
    {
     "at": "q2",
     "text": "Coast 28.5°N · speed, direction, landfall?",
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
     "text": "Degrees → miles · ÷ 6 h · distance left ÷ speed",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Track math",
   "diagram": {
    "w": 900,
    "h": 400,
    "parts": [
     {
      "k": "label",
      "at": [
       450,
       80
      ],
      "s": "1° of latitude ≈ 69 miles",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       180
      ],
      "s": "speed = distance ÷ hours between fixes",
      "size": 32,
      "color": "#2a2440",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       280
      ],
      "s": "latitude up = moving north",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "1° latitude ≈ 69 miles",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "speed = distance ÷ time between fixes",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Latitude up = north",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Speed, then landfall",
   "diagram": {
    "w": 900,
    "h": 600,
    "parts": [
     {
      "k": "rect",
      "at": [
       150,
       60.0
      ],
      "w": 600,
      "h": 500.0,
      "text": null,
      "fill": "#eaf2fb",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 0.01
     },
     {
      "k": "poly",
      "pts": [
       [
        150,
        60.0
       ],
       [
        750,
        60.0
       ],
       [
        750,
        136.9230769230769
       ],
       [
        150,
        136.9230769230769
       ]
      ],
      "color": "#e8efe0"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        136.9230769230769
       ],
       [
        750,
        136.9230769230769
       ]
      ],
      "color": "#8a6f3d",
      "w": 5
     },
     {
      "k": "label",
      "at": [
       760,
       136.9230769230769
      ],
      "s": "coast 28.5°N",
      "size": 22,
      "color": "#8a6f3d",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        560.0
       ],
       [
        750,
        560.0
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       560.0
      ],
      "s": "23°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        483.0769230769231
       ],
       [
        750,
        483.0769230769231
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       483.0769230769231
      ],
      "s": "24°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        406.1538461538462
       ],
       [
        750,
        406.1538461538462
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       406.1538461538462
      ],
      "s": "25°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        329.2307692307692
       ],
       [
        750,
        329.2307692307692
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       329.2307692307692
      ],
      "s": "26°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        252.30769230769232
       ],
       [
        750,
        252.30769230769232
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       252.30769230769232
      ],
      "s": "27°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        175.38461538461536
       ],
       [
        750,
        175.38461538461536
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       175.38461538461536
      ],
      "s": "28°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        98.46153846153845
       ],
       [
        750,
        98.46153846153845
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       98.46153846153845
      ],
      "s": "29°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "circle",
      "at": [
       450,
       483.0769230769231
      ],
      "r": 14,
      "fill": "#d9384a",
      "text": null,
      "stroke": "#ffffff",
      "lw": 3
     },
     {
      "k": "label",
      "at": [
       475,
       483.0769230769231
      ],
      "s": "24.0°N · noon",
      "size": 24,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       450,
       367.6923076923077
      ],
      "r": 14,
      "fill": "#d9384a",
      "text": null,
      "stroke": "#ffffff",
      "lw": 3
     },
     {
      "k": "label",
      "at": [
       475,
       367.6923076923077
      ],
      "s": "25.5°N · 6 PM",
      "size": 24,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       450,
       467.0769230769231
      ],
      "b": [
       450,
       383.6923076923077
      ],
      "color": "#d9384a",
      "label": null,
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        450,
        351.6923076923077
       ],
       [
        450,
        142.9230769230769
       ]
      ],
      "color": "#d9384a",
      "w": 4,
      "dash": [
       10,
       8
      ],
      "show": 2
     },
     {
      "k": "circle",
      "at": [
       450,
       136.9230769230769
      ],
      "r": 12,
      "fill": "#b3402e",
      "text": null,
      "stroke": false,
      "show": 3
     },
     {
      "k": "label",
      "at": [
       470,
       120
      ],
      "s": "landfall ≈ 6 AM",
      "size": 26,
      "color": "#b3402e",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "25.5 − 24.0 = 1.5° north"
    },
    {
     "at": "s2",
     "text": "1.5 × 69 ≈ 104 mi in 6 h ≈ 17 mph"
    },
    {
     "at": "s3",
     "text": "3.0° to the coast ≈ 207 mi"
    },
    {
     "at": "s4",
     "text": "207 ÷ 17.25 ≈ 12 h → landfall ≈ 6 AM",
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
     "text": "✗ 104 mph → it's 104 miles per 6 hours",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 69 miles for longitude → it shrinks toward the poles",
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
    "h": 600,
    "parts": [
     {
      "k": "rect",
      "at": [
       150,
       60.0
      ],
      "w": 600,
      "h": 500.0,
      "text": null,
      "fill": "#eaf2fb",
      "size": 30,
      "tc": null,
      "stroke": false,
      "r": 0.01
     },
     {
      "k": "poly",
      "pts": [
       [
        150,
        60.0
       ],
       [
        750,
        60.0
       ],
       [
        750,
        148.88888888888897
       ],
       [
        150,
        148.88888888888897
       ]
      ],
      "color": "#e8efe0"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        148.88888888888897
       ],
       [
        750,
        148.88888888888897
       ]
      ],
      "color": "#8a6f3d",
      "w": 5
     },
     {
      "k": "label",
      "at": [
       760,
       148.88888888888897
      ],
      "s": "coast 23.2°N",
      "size": 22,
      "color": "#8a6f3d",
      "align": "left"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        504.44444444444446
       ],
       [
        750,
        504.44444444444446
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       504.44444444444446
      ],
      "s": "20°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        393.33333333333337
       ],
       [
        750,
        393.33333333333337
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       393.33333333333337
      ],
      "s": "21°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        282.22222222222223
       ],
       [
        750,
        282.22222222222223
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       282.22222222222223
      ],
      "s": "22°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        171.1111111111111
       ],
       [
        750,
        171.1111111111111
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       171.1111111111111
      ],
      "s": "23°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        150,
        60.0
       ],
       [
        750,
        60.0
       ]
      ],
      "color": "#c9c3d8",
      "w": 1.5,
      "dash": [
       6,
       6
      ]
     },
     {
      "k": "label",
      "at": [
       140,
       60.0
      ],
      "s": "24°N",
      "size": 20,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "circle",
      "at": [
       450,
       504.44444444444446
      ],
      "r": 14,
      "fill": "#d9384a",
      "text": null,
      "stroke": "#ffffff",
      "lw": 3
     },
     {
      "k": "label",
      "at": [
       475,
       504.44444444444446
      ],
      "s": "20.0°N · midnight",
      "size": 24,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       450,
       415.5555555555555
      ],
      "r": 14,
      "fill": "#d9384a",
      "text": null,
      "stroke": "#ffffff",
      "lw": 3
     },
     {
      "k": "label",
      "at": [
       475,
       415.5555555555555
      ],
      "s": "20.8°N · 6 AM",
      "size": 24,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "arrow",
      "a": [
       450,
       488.44444444444446
      ],
      "b": [
       450,
       431.5555555555555
      ],
      "color": "#d9384a",
      "label": null
     },
     {
      "k": "wire",
      "pts": [
       [
        450,
        399.5555555555555
       ],
       [
        450,
        154.88888888888897
       ]
      ],
      "color": "#d9384a",
      "w": 4,
      "dash": [
       10,
       8
      ]
     },
     {
      "k": "circle",
      "at": [
       450,
       148.88888888888897
      ],
      "r": 12,
      "fill": "#b3402e",
      "text": null,
      "stroke": false,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       470,
       90
      ],
      "s": "landfall ≈ midnight",
      "size": 26,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Midnight 20.0°N · 6 AM 20.8°N · coast 23.2°N",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "0.8 × 69 ≈ 55 mi ÷ 6 h ≈ 9 mph"
    },
    {
     "at": "ans2",
     "text": "2.4° ≈ 166 mi → ≈ 18 h → near midnight",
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
     "text": "Degrees × 69 · ÷ hours · distance left ÷ speed",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
