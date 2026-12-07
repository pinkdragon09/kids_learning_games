window.PROBLEM = {
 "title": "The Field Between Two Charges",
 "text": [
  "+3 C at x = −3 m and +3 C at x = +3 m.",
  "Find the electric field at x = 1 m.",
  "Then flip the left charge to −3 C. Find it again."
 ],
 "plan": "E = kq/r² from each → add with directions",
 "diagram": {
  "w": 760,
  "h": 240,
  "parts": [
   {
    "k": "arrow",
    "a": [
     30,
     150
    ],
    "b": [
     740,
     150
    ],
    "color": "#9a94ab"
   },
   {
    "k": "wire",
    "pts": [
     [
      80,
      140
     ],
     [
      80,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     80,
     78
    ],
    "s": "−3",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      378,
      140
     ],
     [
      378,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     378,
     78
    ],
    "s": "0",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      480,
      140
     ],
     [
      480,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     480,
     78
    ],
    "s": "1",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      680,
      140
     ],
     [
      680,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     680,
     78
    ],
    "s": "+3",
    "size": 26,
    "align": "center"
   },
   {
    "k": "q",
    "at": [
     80,
     150
    ],
    "sign": "+",
    "label": "+3 C",
    "id": "qL"
   },
   {
    "k": "q",
    "at": [
     680,
     150
    ],
    "sign": "+",
    "label": "+3 C",
    "id": "qR"
   },
   {
    "k": "dot",
    "at": [
     480,
     150
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "E_L = k·3/4² = 3k/16  (→)",
   "hi": [
    "qL"
   ]
  },
  {
   "at": "s2",
   "eq": "E_R = k·3/2² = 12k/16  (←)",
   "hi": [
    "qR"
   ]
  },
  {
   "at": "s3",
   "eq": "E = 12k/16 − 3k/16 = 9k/16  (←)"
  },
  {
   "at": "s4",
   "eq": "Flipped: 3k/16 + 12k/16 = 15k/16  (←)",
   "hi": [
    "qL"
   ]
  }
 ],
 "answer": "9k/16 ←, then 15k/16 ←",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 25"
};
