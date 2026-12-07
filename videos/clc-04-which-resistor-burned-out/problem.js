window.PROBLEM = {
 "title": "Which Resistor Burned Out?",
 "text": [
  "12 V battery. R1 = 6 Ω in series with R2 || R3 (6 Ω each).",
  "One resistor burns out (opens).",
  "The battery current drops from 1.33 A to 1.00 A. Which one?"
 ],
 "plan": "test each open resistor → compare currents",
 "diagram": {
  "w": 680,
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
      160,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R1",
    "a": [
     160,
     40
    ],
    "b": [
     340,
     40
    ],
    "label": "R1 6 Ω"
   },
   {
    "k": "wire",
    "pts": [
     [
      340,
      40
     ],
     [
      600,
      40
     ]
    ]
   },
   {
    "k": "R",
    "id": "R2",
    "a": [
     440,
     40
    ],
    "b": [
     440,
     280
    ],
    "label": "R2 6 Ω",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "R3",
    "a": [
     600,
     40
    ],
    "b": [
     600,
     280
    ],
    "label": "R3 6 Ω",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      600,
      280
     ],
     [
      60,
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
    "label": "12 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "dot",
    "at": [
     440,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     440,
     280
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "Normal: 6 + 3 = 9 Ω → I = 1.33 A"
  },
  {
   "at": "s2",
   "eq": "R1 open → I = 0 A  ✗",
   "hi": [
    "R1"
   ]
  },
  {
   "at": "s3",
   "eq": "R2 open → 6 + 6 = 12 Ω → I = 1 A  ✓",
   "hi": [
    "R2"
   ]
  },
  {
   "at": "s4",
   "eq": "R3 open → same, 1 A  ✓",
   "hi": [
    "R3"
   ]
  }
 ],
 "answer": "R2 or R3",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 4"
};
