window.PROBLEM = {
 "title": "Where Is the Field Zero?",
 "text": [
  "+9.0 µC at x = 0 and +4.0 µC at x = 1.00 m.",
  "Where between them is the electric field zero?",
  "What is the potential there?"
 ],
 "plan": "equal fields → square roots → V = Σ kq/r",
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
     740,
     150
    ],
    "color": "#9a94ab"
   },
   {
    "k": "wire",
    "pts": [
     [
      100,
      140
     ],
     [
      100,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     100,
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
      460,
      140
     ],
     [
      460,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     460,
     78
    ],
    "s": "0.6",
    "size": 26,
    "align": "center"
   },
   {
    "k": "wire",
    "pts": [
     [
      700,
      140
     ],
     [
      700,
      160
     ]
    ]
   },
   {
    "k": "label",
    "at": [
     700,
     78
    ],
    "s": "1.00 m",
    "size": 26,
    "align": "center"
   },
   {
    "k": "q",
    "at": [
     100,
     150
    ],
    "sign": "+",
    "label": "+9 µC"
   },
   {
    "k": "q",
    "at": [
     700,
     150
    ],
    "sign": "+",
    "label": "+4 µC"
   },
   {
    "k": "dot",
    "at": [
     460,
     150
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "9/x² = 4/(1 − x)²"
  },
  {
   "at": "s2",
   "eq": "3/x = 2/(1 − x)  →  x = 0.6 m"
  },
  {
   "at": "s3",
   "eq": "V = k(9µ/0.6 + 4µ/0.4) = k × 25 × 10⁻⁶"
  }
 ],
 "answer": "x = 0.6 m,  V ≈ 2.2 × 10⁵ V",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 33",
 "check": "Zero field ≠ zero voltage!"
};
