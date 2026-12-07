window.PROBLEM = {
 "title": "Two NOR Gates That Remember",
 "text": [
  "Two NOR gates are cross-coupled. Free inputs: TOP and BOTTOM.",
  "Output Q comes from the top gate. Start: both inputs 0, Q = 1.",
  "Then: BOTTOM→1, BOTTOM→0, TOP→1, TOP→0, BOTTOM→1, BOTTOM→0. Find Q after each."
 ],
 "plan": "a 1 into a NOR forces 0; 0 0 holds",
 "diagram": {
  "w": 640,
  "h": 340,
  "parts": [
   {
    "k": "gate",
    "at": [
     330,
     90
    ],
    "type": "NOR",
    "id": "g1",
    "label": "Q"
   },
   {
    "k": "gate",
    "at": [
     330,
     250
    ],
    "type": "NOR",
    "id": "g2",
    "label": "Q̄"
   },
   {
    "k": "wire",
    "pts": [
     [
      60,
      70
     ],
     [
      280,
      70
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      60,
      270
     ],
     [
      280,
      270
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      390,
      90
     ],
     [
      560,
      90
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      390,
      250
     ],
     [
      560,
      250
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      470,
      90
     ],
     [
      470,
      140
     ],
     [
      220,
      200
     ],
     [
      220,
      230
     ],
     [
      280,
      230
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      470,
      250
     ],
     [
      470,
      200
     ],
     [
      220,
      140
     ],
     [
      220,
      110
     ],
     [
      280,
      110
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     40,
     70
    ],
    "s": "TOP",
    "size": 26,
    "align": "right"
   },
   {
    "k": "label",
    "at": [
     40,
     270
    ],
    "s": "BOTTOM",
    "size": 26,
    "align": "right"
   },
   {
    "k": "label",
    "at": [
     600,
     90
    ],
    "s": "Q",
    "size": 34,
    "align": "center",
    "color": "#6b3fc4"
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "BOTTOM = 1  →  Q = 1",
   "hi": [
    "g2"
   ]
  },
  {
   "at": "s2",
   "eq": "BOTTOM = 0  →  Q = 1 (hold)"
  },
  {
   "at": "s3",
   "eq": "TOP = 1  →  Q = 0",
   "hi": [
    "g1"
   ]
  },
  {
   "at": "s3",
   "frac": 0.65,
   "eq": "TOP = 0  →  Q = 0 (hold)"
  },
  {
   "at": "s4",
   "eq": "BOTTOM = 1  →  Q = 1",
   "hi": [
    "g2"
   ]
  },
  {
   "at": "s4",
   "frac": 0.65,
   "eq": "BOTTOM = 0  →  Q = 1 (hold)"
  }
 ],
 "answer": "Q: 1, 1, 0, 0, 1, 1",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 11",
 "check": "Same inputs (0, 0), different outputs → it's memory!"
};
