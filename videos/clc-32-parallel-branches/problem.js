window.PROBLEM = {
 "title": "Two Branches, Two Currents",
 "text": [
  "A 6 V battery. R1 = 2 Ω directly across it,",
  "in parallel with R2 = 1 Ω + R3 = 2 Ω in series.",
  "Find R_eq, every branch current and the total current."
 ],
 "plan": "each branch sees the full 6 V",
 "diagram": {
  "w": 640,
  "h": 320,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      280
     ],
     [
      60,
      40
     ],
     [
      580,
      40
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      60,
      280
     ],
     [
      580,
      280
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
     220
    ],
    "label": "6 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "R1",
    "a": [
     300,
     40
    ],
    "b": [
     300,
     280
    ],
    "label": "R1 2 Ω",
    "labelOff": [
     44,
     0
    ]
   },
   {
    "k": "R",
    "id": "R2",
    "a": [
     580,
     40
    ],
    "b": [
     580,
     160
    ],
    "label": "R2 1 Ω",
    "labelOff": [
     -44,
     0
    ]
   },
   {
    "k": "R",
    "id": "R3",
    "a": [
     580,
     160
    ],
    "b": [
     580,
     280
    ],
    "label": "R3 2 Ω",
    "labelOff": [
     -44,
     0
    ]
   },
   {
    "k": "dot",
    "at": [
     300,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     300,
     280
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "I₁ = 6 V ÷ 2 Ω = 3 A",
   "hi": [
    "R1"
   ],
   "notes": [
    [
     380,
     120,
     "3 A"
    ]
   ]
  },
  {
   "at": "s2",
   "eq": "I₂₃ = 6 V ÷ (1 + 2) Ω = 2 A",
   "hi": [
    "R2",
    "R3"
   ],
   "notes": [
    [
     500,
     100,
     "2 A"
    ]
   ]
  },
  {
   "at": "s3",
   "eq": "I = 3 + 2 = 5 A;  R_eq = 6 ÷ 5 = 1.2 Ω"
  }
 ],
 "answer": "1.2 Ω;  3 A + 2 A = 5 A",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 32",
 "check": "Check: 2 ∥ 3 = 6/5 = 1.2 Ω ✓"
};
