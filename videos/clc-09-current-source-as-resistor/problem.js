window.PROBLEM = {
 "title": "The Current Source That Acts Like a Resistor",
 "text": [
  "3.0 V feeds node B through 200 Ω.",
  "From B to ground: a voltage-controlled current source,",
  "I = k·V_B with k = 5 mS (it senses its own voltage).",
  "Find V_B."
 ],
 "plan": "I = kV means R = 1/k → divider",
 "diagram": {
  "w": 640,
  "h": 300,
  "parts": [
   {
    "k": "wire",
    "pts": [
     [
      60,
      260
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
    "id": "Rt",
    "a": [
     160,
     40
    ],
    "b": [
     400,
     40
    ],
    "label": "200 Ω"
   },
   {
    "k": "wire",
    "pts": [
     [
      400,
      40
     ],
     [
      560,
      40
     ],
     [
      560,
      80
     ]
    ]
   },
   {
    "k": "fuse",
    "id": "src",
    "a": [
     560,
     80
    ],
    "b": [
     560,
     220
    ],
    "label": "I = k·V_B",
    "labelOff": [
     40,
     0
    ]
   },
   {
    "k": "wire",
    "pts": [
     [
      560,
      220
     ],
     [
      560,
      260
     ],
     [
      60,
      260
     ]
    ]
   },
   {
    "k": "bat",
    "a": [
     60,
     90
    ],
    "b": [
     60,
     210
    ],
    "label": "3.0 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "label",
    "at": [
     470,
     20
    ],
    "s": "B",
    "size": 34,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "dot",
    "at": [
     560,
     40
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "R = 1/k = 1 ÷ 0.005 = 200 Ω",
   "hi": [
    "src"
   ]
  },
  {
   "at": "s2",
   "eq": "V_B = 3.0 × 200 ÷ (200 + 200)"
  },
  {
   "at": "s3",
   "eq": "Equal halves → 1.5 V"
  }
 ],
 "answer": "V_B = 1.5 V",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 9",
 "check": "Check: I = 0.005 × 1.5 = 7.5 mA both parts ✓"
};
