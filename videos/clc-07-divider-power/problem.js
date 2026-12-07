window.PROBLEM = {
 "title": "Power in a Voltage Divider",
 "text": [
  "A 12 V source drives 2.0 kΩ and 4.0 kΩ in series.",
  "How much power does the 4.0 kΩ resistor use?"
 ],
 "plan": "total R → current → P = I²R",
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
    "label": "12 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "Ra",
    "a": [
     200,
     40
    ],
    "b": [
     420,
     40
    ],
    "label": "2.0 kΩ"
   },
   {
    "k": "R",
    "id": "Rb",
    "a": [
     580,
     60
    ],
    "b": [
     580,
     240
    ],
    "label": "4.0 kΩ",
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
   "eq": "R = 2.0 k + 4.0 k = 6.0 kΩ"
  },
  {
   "at": "s2",
   "eq": "I = 12 V ÷ 6000 Ω = 2 mA",
   "notes": [
    [
     310,
     100,
     "2 mA"
    ]
   ]
  },
  {
   "at": "s3",
   "eq": "P = (0.002)² × 4000",
   "hi": [
    "Rb"
   ]
  }
 ],
 "answer": "P = 0.016 W = 16 mW",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 7",
 "check": "Check: V = 8 V, P = 8 × 0.002 = 0.016 W ✓"
};
