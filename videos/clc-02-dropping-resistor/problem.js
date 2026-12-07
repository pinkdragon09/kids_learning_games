window.PROBLEM = {
 "title": "Run a 4 V Bulb on 12 V",
 "text": [
  "A bulb is rated 4 V and has 8 Ω resistance.",
  "You only have a 12 V battery.",
  "What series resistor makes it glow normally, and how much power does that resistor waste?"
 ],
 "plan": "bulb current → leftover voltage → R = V ÷ I",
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
      580,
      40
     ],
     [
      580,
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
    "label": "12 V",
    "labelOff": [
     -40,
     0
    ]
   },
   {
    "k": "bulb",
    "id": "bulb",
    "a": [
     200,
     40
    ],
    "b": [
     420,
     40
    ],
    "label": "bulb 8 Ω"
   },
   {
    "k": "R",
    "id": "Rs",
    "a": [
     580,
     60
    ],
    "b": [
     580,
     240
    ],
    "label": "R = ?",
    "labelOff": [
     40,
     0
    ]
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "I = 4 V ÷ 8 Ω = 0.5 A",
   "hi": [
    "bulb"
   ],
   "notes": [
    [
     300,
     110,
     "0.5 A"
    ]
   ]
  },
  {
   "at": "s2",
   "eq": "V_R = 12 − 4 = 8 V",
   "hi": [
    "Rs"
   ]
  },
  {
   "at": "s3",
   "eq": "R = 8 V ÷ 0.5 A = 16 Ω",
   "hi": [
    "Rs"
   ]
  }
 ],
 "answer": "R = 16 Ω",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 2",
 "check": "It wastes P = 8 V × 0.5 A = 4 W"
};
