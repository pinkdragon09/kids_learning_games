window.PROBLEM = {
 "title": "Balance the Bridge, Find the Mystery Resistor",
 "text": [
  "Left arm: 220 Ω on top, adjustable R2 below.",
  "Right arm: 330 Ω on top, unknown Rx below.",
  "The meter between the middles reads 0 V when R2 = 400 Ω. Find Rx."
 ],
 "plan": "balanced → ratios match",
 "diagram": {
  "w": 640,
  "h": 380,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      340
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
      340
     ],
     [
      580,
      340
     ]
    ]
   },
   {
    "k": "bat",
    "a": [
     60,
     120
    ],
    "b": [
     60,
     260
    ],
    "label": "9 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "R",
    "id": "Ra",
    "a": [
     200,
     40
    ],
    "b": [
     200,
     190
    ],
    "label": "220 Ω",
    "labelOff": [
     -44,
     0
    ]
   },
   {
    "k": "R",
    "id": "R2",
    "a": [
     200,
     190
    ],
    "b": [
     200,
     340
    ],
    "label": "R2",
    "labelOff": [
     -44,
     0
    ]
   },
   {
    "k": "R",
    "id": "Rc",
    "a": [
     480,
     40
    ],
    "b": [
     480,
     190
    ],
    "label": "330 Ω",
    "labelOff": [
     44,
     0
    ]
   },
   {
    "k": "R",
    "id": "Rx",
    "a": [
     480,
     190
    ],
    "b": [
     480,
     340
    ],
    "label": "Rx",
    "labelOff": [
     44,
     0
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      200,
      190
     ],
     [
      304,
      190
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      376,
      190
     ],
     [
      480,
      190
     ]
    ]
   },
   {
    "k": "meter",
    "at": [
     340,
     190
    ],
    "letter": "V",
    "id": "Vm",
    "label": "0 V"
   },
   {
    "k": "dot",
    "at": [
     200,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     480,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     200,
     340
    ]
   },
   {
    "k": "dot",
    "at": [
     480,
     340
    ]
   },
   {
    "k": "dot",
    "at": [
     200,
     190
    ]
   },
   {
    "k": "dot",
    "at": [
     480,
     190
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "0 V → balanced",
   "hi": [
    "Vm"
   ]
  },
  {
   "at": "s2",
   "eq": "220 / 400 = 330 / Rx",
   "hi": [
    "Ra",
    "R2",
    "Rc",
    "Rx"
   ]
  },
  {
   "at": "s3",
   "eq": "Rx = 330 × 400 ÷ 220"
  }
 ],
 "answer": "Rx = 600 Ω",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 30",
 "check": "The battery voltage doesn't matter when balanced!"
};
