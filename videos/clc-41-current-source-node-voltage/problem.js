window.PROBLEM = {
 "title": "A Current Source Pushing Uphill",
 "text": [
  "A voltage-controlled current source has k = 3 S.",
  "A 2 V battery sits across its control terminals.",
  "Its current flows from ground UP through a 10 Ω resistor into node A. Find V_A."
 ],
 "plan": "I = k·V_control → V = IR, watch the direction",
 "diagram": {
  "w": 600,
  "h": 320,
  "parts": [
   {
    "k": "R",
    "id": "R10",
    "a": [
     300,
     280
    ],
    "b": [
     300,
     60
    ],
    "label": "10 Ω",
    "labelOff": [
     -50,
     0
    ]
   },
   {
    "k": "ground",
    "at": [
     300,
     280
    ]
   },
   {
    "k": "arrow",
    "a": [
     400,
     230
    ],
    "b": [
     400,
     110
    ],
    "label": "I",
    "lx": 30,
    "ly": 0,
    "color": "#e0762a"
   },
   {
    "k": "label",
    "at": [
     300,
     30
    ],
    "s": "A",
    "size": 36,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "dot",
    "at": [
     300,
     60
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "I = k·V = 3 S × 2 V = 6 A"
  },
  {
   "at": "s2",
   "eq": "V_R = 6 A × 10 Ω = 60 V",
   "hi": [
    "R10"
   ]
  },
  {
   "at": "s3",
   "eq": "current flows ground → A, so A is lower"
  }
 ],
 "answer": "V_A = −60 V",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 41"
};
