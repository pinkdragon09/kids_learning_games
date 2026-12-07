window.PROBLEM = {
 "title": "Every Current, Every Voltage",
 "text": [
  "12 V battery. R1 = 4 Ω in series with R2 = 6 Ω,",
  "and R2 is in parallel with R3 + R4 (6 Ω each, in series).",
  "Find R_eq, the current through R3, and the voltage at point 1 (after R1)."
 ],
 "plan": "combine → total current → current divider",
 "diagram": {
  "w": 700,
  "h": 340,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      300
     ],
     [
      60,
      40
     ],
     [
      140,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R1",
    "a": [
     140,
     40
    ],
    "b": [
     300,
     40
    ],
    "label": "R1 4 Ω"
   },
   {
    "k": "wire",
    "pts": [
     [
      300,
      40
     ],
     [
      620,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R2",
    "a": [
     420,
     40
    ],
    "b": [
     420,
     300
    ],
    "label": "R2 6 Ω",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "R3",
    "a": [
     620,
     40
    ],
    "b": [
     620,
     170
    ],
    "label": "R3 6 Ω",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "R4",
    "a": [
     620,
     170
    ],
    "b": [
     620,
     300
    ],
    "label": "R4 6 Ω",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      620,
      300
     ],
     [
      60,
      300
     ]
    ]
   },
   {
    "k": "bat",
    "a": [
     60,
     100
    ],
    "b": [
     60,
     240
    ],
    "label": "12 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "label",
    "at": [
     360,
     76
    ],
    "s": "1",
    "size": 32,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "dot",
    "at": [
     420,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     420,
     300
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "R3 + R4 = 12 Ω;  6 || 12 = 4 Ω",
   "hi": [
    "R2",
    "R3",
    "R4"
   ]
  },
  {
   "at": "s2",
   "eq": "R_eq = 4 + 4 = 8 Ω,  I = 12 ÷ 8 = 1.5 A",
   "notes": [
    [
     220,
     100,
     "1.5 A"
    ]
   ]
  },
  {
   "at": "s3",
   "eq": "I₃ = 1.5 × 6 ÷ (6 + 12) = 0.5 A",
   "hi": [
    "R3"
   ],
   "notes": [
    [
     540,
     110,
     "0.5 A"
    ]
   ]
  },
  {
   "at": "s4",
   "eq": "V₁ = 12 − 1.5 × 4 = 6 V",
   "hi": [
    "R1"
   ]
  }
 ],
 "answer": "8 Ω,  0.5 A,  6 V",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 23",
 "check": "R2 gets 1.0 A: 1.0 + 0.5 = 1.5 A ✓"
};
