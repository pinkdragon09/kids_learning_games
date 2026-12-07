window.PROBLEM = {
 "title": "Detective: What's in the Box?",
 "text": [
  "A battery, a 1.0 kΩ resistor and a mystery part are in series.",
  "The resistor's voltage starts at 10 V and decays;",
  "at t = 6.0 s it reads 1.35 V. Identify the part, the battery and τ."
 ],
 "plan": "decay → capacitor; 1.35 = 10/e² → 2τ = 6 s",
 "diagram": {
  "w": 640,
  "h": 300,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      260
     ],
     [
      60,
      40
     ],
     [
      580,
      40
     ],
     [
      580,
      260
     ],
     [
      60,
      260
     ]
    ]
   },
   {
    "k": "bat",
    "a": [
     60,
     90
    ],
    "b": [
     60,
     210
    ],
    "label": "?",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "Rk",
    "a": [
     200,
     40
    ],
    "b": [
     420,
     40
    ],
    "label": "1.0 kΩ"
   },
   {
    "k": "fuse",
    "id": "box",
    "a": [
     580,
     60
    ],
    "b": [
     580,
     240
    ],
    "label": "?",
    "labelOff": [
     40,
     0
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "decaying I → capacitor;  V_battery = 10 V",
   "hi": [
    "box"
   ]
  },
  {
   "at": "s2",
   "eq": "10 ÷ 1.35 ≈ 7.39 = e²  →  t = 2τ"
  },
  {
   "at": "s3",
   "eq": "τ = 3.0 s;  C = τ/R = 3 ÷ 1000"
  }
 ],
 "answer": "Capacitor, 10 V, τ = 3 s (C = 3 mF)",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 31",
 "check": "After τ: 37%; after 2τ: 13.5%"
};
