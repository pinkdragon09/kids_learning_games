window.PROBLEM = {
 "title": "Tug of War on a Charge",
 "text": [
  "+3 C at x = 0, −2 C at x = 2 m, +4 C at x = 6 m.",
  "Find the net force on the −2 C charge."
 ],
 "plan": "force from each charge → add with directions",
 "diagram": {
  "w": 760,
  "h": 240,
  "parts": [
   {
    "k": "arrow",
    "a": [
     40,
     150
    ],
    "b": [
     730,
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
    "s": "0",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      300,
      140
     ],
     [
      300,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     300,
     78
    ],
    "s": "2 m",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      520,
      140
     ],
     [
      520,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     520,
     78
    ],
    "s": "4 m",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      710,
      140
     ],
     [
      710,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     710,
     78
    ],
    "s": "6 m",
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
    "label": "+3 C"
   },
   {
    "k": "q",
    "at": [
     300,
     150
    ],
    "sign": "-",
    "label": "−2 C",
    "id": "q2"
   },
   {
    "k": "q",
    "at": [
     710,
     150
    ],
    "sign": "+",
    "label": "+4 C"
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "F₁ = k·3·2 / 2² = 1.5k  (left)",
   "hi": [
    "q2"
   ]
  },
  {
   "at": "s2",
   "eq": "F₂ = k·4·2 / 4² = 0.5k  (right)"
  },
  {
   "at": "s3",
   "eq": "F = 1.5k − 0.5k = 1.0k  (left)"
  }
 ],
 "answer": "F ≈ 9.0 × 10⁹ N, left",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 1"
};
