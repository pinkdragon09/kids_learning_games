window.PROBLEM = {
 "title": "Charge Two Capacitors, Then Share",
 "text": [
  "A 12 V battery charges C1 = 2 µF and C2 = 4 µF in series.",
  "Then C2 alone is connected to an empty C3 = 4 µF.",
  "Find the charge and V1 first, then the shared voltage and the energy lost."
 ],
 "plan": "series: same Q → then Q is conserved when shared",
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
    "k": "C",
    "id": "C1",
    "a": [
     200,
     40
    ],
    "b": [
     420,
     40
    ],
    "label": "C1 2 µF"
   },
   {
    "k": "C",
    "id": "C2",
    "a": [
     580,
     60
    ],
    "b": [
     580,
     240
    ],
    "label": "C2 4 µF",
    "labelOff": [
     -44,
     0
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "C_s = (2 × 4) ÷ 6 = 4/3 µF;  Q = 4/3 × 12 = 16 µC",
   "hi": [
    "C1",
    "C2"
   ]
  },
  {
   "at": "s2",
   "eq": "V₁ = 16 ÷ 2 = 8 V;  V₂ = 16 ÷ 4 = 4 V",
   "hi": [
    "C1"
   ]
  },
  {
   "at": "s3",
   "eq": "share: V = 16 µC ÷ (4 + 4) µF = 2 V"
  },
  {
   "at": "s4",
   "eq": "U: 32 µJ → 16 µJ"
  }
 ],
 "answer": "16 µC, 8 V;  then 2 V, 16 µJ lost",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 42",
 "check": "Sharing between capacitors always loses energy as heat"
};
