window.PROBLEM = {
 "title": "The Infinite Resistor Ladder",
 "text": [
  "Every resistor is 2 Ω. Stage 1 is one resistor.",
  "Each new stage: put the old network in series with 2 Ω,",
  "then put another 2 Ω across the whole thing.",
  "What does the infinite ladder approach?"
 ],
 "plan": "build a few stages → set R_next = R",
 "diagram": {
  "w": 820,
  "h": 300,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      60
     ],
     [
      700,
      60
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      60,
      240
     ],
     [
      700,
      240
     ]
    ]
   },
   {
    "k": "R",
    "id": "a",
    "a": [
     120,
     60
    ],
    "b": [
     120,
     240
    ],
    "label": "2",
    "labelOff": [
     34,
     0
    ]
   },
   {
    "k": "R",
    "id": "s1",
    "a": [
     180,
     60
    ],
    "b": [
     300,
     60
    ],
    "label": "2"
   },
   {
    "k": "R",
    "id": "b",
    "a": [
     340,
     60
    ],
    "b": [
     340,
     240
    ],
    "label": "2",
    "labelOff": [
     34,
     0
    ]
   },
   {
    "k": "R",
    "id": "s2",
    "a": [
     400,
     60
    ],
    "b": [
     520,
     60
    ],
    "label": "2"
   },
   {
    "k": "R",
    "id": "c",
    "a": [
     560,
     60
    ],
    "b": [
     560,
     240
    ],
    "label": "2",
    "labelOff": [
     34,
     0
    ]
   },
   {
    "k": "label",
    "at": [
     760,
     150
    ],
    "s": "…",
    "size": 60,
    "align": "center"
   },
   {
    "k": "label",
    "at": [
     40,
     150
    ],
    "s": "R →",
    "size": 30,
    "align": "center"
   },
   {
    "k": "dot",
    "at": [
     120,
     60
    ]
   },
   {
    "k": "dot",
    "at": [
     120,
     240
    ]
   },
   {
    "k": "dot",
    "at": [
     340,
     60
    ]
   },
   {
    "k": "dot",
    "at": [
     340,
     240
    ]
   },
   {
    "k": "dot",
    "at": [
     560,
     60
    ]
   },
   {
    "k": "dot",
    "at": [
     560,
     240
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "R₂ = 2 || (2 + 2) = 1.333 Ω"
  },
  {
   "at": "s2",
   "eq": "R₃ = 2 || (2 + 1.333) = 1.25 Ω"
  },
  {
   "at": "s3",
   "eq": "R = 2 || (2 + R)"
  },
  {
   "at": "s4",
   "eq": "R² + 2R − 4 = 0  →  R = √5 − 1"
  }
 ],
 "answer": "R = √5 − 1 ≈ 1.24 Ω",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 10",
 "check": "Stage 4 is already 1.238 Ω"
};
