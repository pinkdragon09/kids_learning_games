window.PROBLEM = {
 "title": "Build Exactly 100 Ω Using Every Resistor",
 "text": [
  "Using ALL of: two 100 Ω, two 200 Ω and one 300 Ω,",
  "build a network of exactly 100 Ω."
 ],
 "plan": "make equal branches, then parallel them",
 "diagram": {
  "w": 640,
  "h": 340,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      80,
      40
     ],
     [
      560,
      40
     ]
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      80,
      300
     ],
     [
      560,
      300
     ]
    ]
   },
   {
    "k": "R",
    "id": "a1",
    "a": [
     160,
     40
    ],
    "b": [
     160,
     170
    ],
    "label": "100",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "a2",
    "a": [
     160,
     170
    ],
    "b": [
     160,
     300
    ],
    "label": "200",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "b1",
    "a": [
     320,
     40
    ],
    "b": [
     320,
     170
    ],
    "label": "100",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "b2",
    "a": [
     320,
     170
    ],
    "b": [
     320,
     300
    ],
    "label": "200",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "R",
    "id": "c",
    "a": [
     480,
     40
    ],
    "b": [
     480,
     300
    ],
    "label": "300",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "label",
    "at": [
     60,
     40
    ],
    "s": "A",
    "size": 34,
    "align": "right",
    "color": "#6b3fc4"
   },
   {
    "k": "label",
    "at": [
     60,
     300
    ],
    "s": "B",
    "size": 34,
    "align": "right",
    "color": "#6b3fc4"
   },
   {
    "k": "dot",
    "at": [
     160,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     320,
     40
    ]
   },
   {
    "k": "dot",
    "at": [
     160,
     300
    ]
   },
   {
    "k": "dot",
    "at": [
     320,
     300
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "100 + 200 = 300 Ω",
   "hi": [
    "a1",
    "a2"
   ]
  },
  {
   "at": "s2",
   "eq": "100 + 200 = 300 Ω",
   "hi": [
    "b1",
    "b2"
   ]
  },
  {
   "at": "s3",
   "eq": "300 || 300 || 300 = 300 ÷ 3",
   "hi": [
    "c"
   ]
  }
 ],
 "answer": "R = 100 Ω ✓",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 38",
 "check": "n equal branches in parallel → R ÷ n"
};
