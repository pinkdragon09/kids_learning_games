window.PROBLEM = {
 "title": "Current in a Charging Capacitor",
 "text": [
  "A 12 V battery charges an empty 4 F capacitor",
  "through a 2 Ω resistor.",
  "What is the current at t = 4 s?"
 ],
 "plan": "τ = RC → I = (V/R)·e^(−t/τ)",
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
    "id": "Rr",
    "a": [
     200,
     40
    ],
    "b": [
     420,
     40
    ],
    "label": "2 Ω"
   },
   {
    "k": "C",
    "id": "Cc",
    "a": [
     580,
     60
    ],
    "b": [
     580,
     240
    ],
    "label": "4 F",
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
   "eq": "τ = RC = 2 × 4 = 8 s"
  },
  {
   "at": "s2",
   "eq": "I₀ = 12 V ÷ 2 Ω = 6 A",
   "hi": [
    "Rr"
   ]
  },
  {
   "at": "s3",
   "eq": "I = 6 · e^(−4/8) = 6 × 0.607"
  }
 ],
 "answer": "I ≈ 3.64 A",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 15",
 "check": "After one τ (8 s) it would be 37% of 6 A"
};
