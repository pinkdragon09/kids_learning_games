window.PROBLEM = {
 "title": "A Nested Network and Its Energy Bill",
 "text": [
  "12 V battery. R1 = 2 Ω in series with: R2 = 12 Ω in parallel with",
  "[R3 = 6 Ω + (R4 = 12 Ω || (R5 + R6 + R7, 4 Ω each))].",
  "Find R_eq, the voltage across R6, and the energy used in 2 hours."
 ],
 "plan": "innermost first → total current → divide twice",
 "diagram": {
  "w": 820,
  "h": 360,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      320
     ],
     [
      60,
      40
     ],
     [
      120,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R1",
    "a": [
     120,
     40
    ],
    "b": [
     240,
     40
    ],
    "label": "R1 2"
   },
   {
    "k": "wire",
    "pts": [
     [
      240,
      40
     ],
     [
      420,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R2",
    "a": [
     300,
     40
    ],
    "b": [
     300,
     320
    ],
    "label": "R2 12",
    "labelOff": [
     -34,
     0
    ]
   },
   {
    "k": "R",
    "id": "R3",
    "a": [
     420,
     40
    ],
    "b": [
     560,
     40
    ],
    "label": "R3 6"
   },
   {
    "k": "wire",
    "pts": [
     [
      560,
      40
     ],
     [
      760,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R4",
    "a": [
     600,
     40
    ],
    "b": [
     600,
     320
    ],
    "label": "R4 12",
    "labelOff": [
     -36,
     0
    ]
   },
   {
    "k": "R",
    "id": "R5",
    "a": [
     760,
     40
    ],
    "b": [
     760,
     130
    ],
    "label": "4",
    "labelOff": [
     -34,
     0
    ]
   },
   {
    "k": "R",
    "id": "R6",
    "a": [
     760,
     130
    ],
    "b": [
     760,
     230
    ],
    "label": "R6 4",
    "labelOff": [
     -34,
     0
    ]
   },
   {
    "k": "R",
    "id": "R7",
    "a": [
     760,
     230
    ],
    "b": [
     760,
     320
    ],
    "label": "4",
    "labelOff": [
     -34,
     0
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      760,
      320
     ],
     [
      60,
      320
     ]
    ]
   },
   {
    "k": "bat",
    "a": [
     60,
     110
    ],
    "b": [
     60,
     250
    ],
    "label": "12 V",
    "labelOff": [
     -40,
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
     320
    ]
   },
   {
    "k": "dot",
    "at": [
     600,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     600,
     320
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "R5+R6+R7 = 12;  12 || 12 = 6 Ω",
   "hi": [
    "R4",
    "R5",
    "R6",
    "R7"
   ]
  },
  {
   "at": "s2",
   "eq": "6 + 6 = 12;  12 || 12 = 6;  R_eq = 2 + 6 = 8 Ω"
  },
  {
   "at": "s3",
   "eq": "I = 1.5 A → 0.75 A → I₆ = 0.375 A",
   "hi": [
    "R6"
   ]
  },
  {
   "at": "s4",
   "eq": "V₆ = 0.375 × 4 = 1.5 V;  E = 18 W × 7200 s"
  }
 ],
 "answer": "8 Ω,  1.5 V,  129.6 kJ",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 24"
};
