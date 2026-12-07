window.PROBLEM = {
 "title": "Step Up the Voltage, Step Down the Current",
 "text": [
  "An ideal transformer steps 240 V at 10 A",
  "up to 6000 V.",
  "Find the turns ratio and the output current."
 ],
 "plan": "V ratio = turns ratio; power in = power out",
 "diagram": {
  "w": 620,
  "h": 300,
  "parts": [
   {
    "k": "coil",
    "a": [
     230,
     60
    ],
    "b": [
     230,
     240
    ],
    "n": 5,
    "flip": true,
    "label": "N₁",
    "labelOff": [
     -60,
     0
    ]
   },
   {
    "k": "core",
    "a": [
     290,
     40
    ],
    "b": [
     290,
     260
    ]
   },
   {
    "k": "core",
    "a": [
     330,
     40
    ],
    "b": [
     330,
     260
    ]
   },
   {
    "k": "coil",
    "a": [
     390,
     60
    ],
    "b": [
     390,
     240
    ],
    "n": 9,
    "label": "N₂",
    "labelOff": [
     60,
     0
    ]
   },
   {
    "k": "label",
    "at": [
     230,
     285
    ],
    "s": "240 V",
    "size": 32,
    "align": "center",
    "color": "#6b3fc4"
   },
   {
    "k": "label",
    "at": [
     390,
     285
    ],
    "s": "6000 V",
    "size": 32,
    "align": "center",
    "color": "#6b3fc4"
   }
  ]
 },
 "steps": [
  {
   "at": "s1",
   "eq": "N₂/N₁ = 6000 ÷ 240 = 25"
  },
  {
   "at": "s2",
   "eq": "P = 240 V × 10 A = 2400 W"
  },
  {
   "at": "s3",
   "eq": "I₂ = 2400 W ÷ 6000 V"
  }
 ],
 "answer": "1 : 25,  I₂ = 0.4 A",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 37",
 "check": "Voltage ×25 → current ÷25: 10 ÷ 25 = 0.4 ✓"
};
