window.PROBLEM = {
 "title": "How Much Work Does the Battery Do?",
 "text": [
  "A 9 V battery is connected to a 30 Ω resistor for 20 s.",
  "How much work does the battery do?"
 ],
 "plan": "P = V²/R → W = P·t",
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
    "label": "9 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "Rw",
    "a": [
     240,
     40
    ],
    "b": [
     460,
     40
    ],
    "label": "30 Ω"
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "P = 9² ÷ 30 = 2.7 W",
   "hi": [
    "Rw"
   ]
  },
  {
   "at": "s2",
   "eq": "W = 2.7 W × 20 s"
  }
 ],
 "answer": "W = 54 J",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 26",
 "check": "Or: I = 0.3 A, W = V·I·t = 9 × 0.3 × 20 ✓"
};
