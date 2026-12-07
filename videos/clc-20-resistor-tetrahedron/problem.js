window.PROBLEM = {
 "title": "A Pyramid of Resistors",
 "text": [
  "Four nodes A, B, C, D; a 12 Ω resistor on every one of the 6 edges.",
  "24 V is applied between A and B.",
  "Find R_AB and the current in edge BC."
 ],
 "plan": "symmetry: C and D at the same voltage → CD carries 0",
 "diagram": {
  "w": 600,
  "h": 420,
  "parts": [
   {
    "k": "R",
    "id": "AB",
    "a": [
     100,
     360
    ],
    "b": [
     500,
     360
    ],
    "label": "12 Ω",
    "labelOff": [
     0,
     40
    ]
   },
   {
    "k": "R",
    "id": "AC",
    "a": [
     100,
     360
    ],
    "b": [
     300,
     60
    ],
    "label": ""
   },
   {
    "k": "R",
    "id": "BC",
    "a": [
     500,
     360
    ],
    "b": [
     300,
     60
    ],
    "label": ""
   },
   {
    "k": "R",
    "id": "AD",
    "a": [
     100,
     360
    ],
    "b": [
     300,
     240
    ],
    "label": ""
   },
   {
    "k": "R",
    "id": "BD",
    "a": [
     500,
     360
    ],
    "b": [
     300,
     240
    ],
    "label": ""
   },
   {
    "k": "R",
    "id": "CD",
    "a": [
     300,
     60
    ],
    "b": [
     300,
     240
    ],
    "label": ""
   },
   {
    "k": "label",
    "at": [
     70,
     390
    ],
    "s": "A",
    "size": 40,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "label",
    "at": [
     530,
     390
    ],
    "s": "B",
    "size": 40,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "label",
    "at": [
     300,
     22
    ],
    "s": "C",
    "size": 40,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "label",
    "at": [
     340,
     268
    ],
    "s": "D",
    "size": 40,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "dot",
    "at": [
     100,
     360
    ]
   },
   {
    "k": "dot",
    "at": [
     500,
     360
    ]
   },
   {
    "k": "dot",
    "at": [
     300,
     60
    ]
   },
   {
    "k": "dot",
    "at": [
     300,
     240
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "V_C = V_D  →  I_CD = 0",
   "hi": [
    "CD"
   ]
  },
  {
   "at": "s2",
   "eq": "R_AB = 12 || 24 || 24 = 6 Ω",
   "hi": [
    "AB"
   ]
  },
  {
   "at": "s3",
   "eq": "I_BC = 24 V ÷ (12 + 12) Ω = 1 A",
   "hi": [
    "AC",
    "BC"
   ]
  }
 ],
 "answer": "R_AB = 6 Ω,  I_BC = 1 A",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 20",
 "check": "Total: 24 V ÷ 6 Ω = 4 A = 2 + 1 + 1 ✓"
};
