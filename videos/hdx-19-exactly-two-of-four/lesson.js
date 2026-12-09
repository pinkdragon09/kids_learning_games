window.LESSON = {
 "title": "Exactly Two of Four Kids: Count the Birth Orders",
 "tag": "HEREDITY  ·  PROBLEM 19  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Heredity",
  "big": "GENE LAB",
  "sub": "Free interactive heredity tutorial · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "items": [
    {
     "at": "hook",
     "text": "Aa × Aa · four children · P(exactly two are aa)?",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "items": [
    {
     "at": "strat1",
     "text": "P(one order) × (number of orders)",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "items": [
    {
     "at": "k1",
     "text": "Each child: aa ¼ · not aa ¾",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Independent births → multiply along one order",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Different orders → add them",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step 1: one order",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "person",
      "at": [
       170,
       120
      ],
      "sex": "f",
      "st": "aff",
      "label": "child 1",
      "g": null
     },
     {
      "k": "person",
      "at": [
       340,
       120
      ],
      "sex": "m",
      "st": "aff",
      "label": "child 2",
      "g": null
     },
     {
      "k": "person",
      "at": [
       510,
       120
      ],
      "sex": "f",
      "st": "un",
      "label": "child 3",
      "g": null
     },
     {
      "k": "person",
      "at": [
       680,
       120
      ],
      "sex": "m",
      "st": "un",
      "label": "child 4",
      "g": null
     },
     {
      "k": "beads",
      "at": [
       170,
       120
      ],
      "g": "aa"
     },
     {
      "k": "beads",
      "at": [
       340,
       120
      ],
      "g": "aa"
     },
     {
      "k": "beads",
      "at": [
       510,
       120
      ],
      "g": "A?"
     },
     {
      "k": "beads",
      "at": [
       680,
       120
      ],
      "g": "A?"
     },
     {
      "k": "label",
      "at": [
       170,
       260
      ],
      "s": "¼",
      "size": 48,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       260
      ],
      "s": "¼",
      "size": 48,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       510,
       260
      ],
      "s": "¾",
      "size": 48,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       680,
       260
      ],
      "s": "¾",
      "size": 48,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       255,
       260
      ],
      "s": "×",
      "size": 40,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       425,
       260
      ],
      "s": "×",
      "size": 40,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       595,
       260
      ],
      "s": "×",
      "size": 40,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       390
      ],
      "s": "= 9/256  (one order)",
      "size": 50,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "aa, aa, A_, A_ → ¼ × ¼ × ¾ × ¾"
    },
    {
     "at": "s2",
     "text": "= 9/256",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step 2: count the orders",
   "diagram": {
    "w": 900,
    "h": 790,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        194.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        546.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        194.0
       ],
       [
        400,
        106.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        194.0
       ],
       [
        400,
        282.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        546.0
       ],
       [
        400,
        458.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        546.0
       ],
       [
        400,
        634.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        106.0
       ],
       [
        570,
        62.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        106.0
       ],
       [
        570,
        150.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        282.0
       ],
       [
        570,
        238.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        282.0
       ],
       [
        570,
        326.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        458.0
       ],
       [
        570,
        414.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        458.0
       ],
       [
        570,
        502.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        634.0
       ],
       [
        570,
        590.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        634.0
       ],
       [
        570,
        678.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        62.0
       ],
       [
        740,
        40.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        62.0
       ],
       [
        740,
        84.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        150.0
       ],
       [
        740,
        128.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        150.0
       ],
       [
        740,
        172.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        238.0
       ],
       [
        740,
        216.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        238.0
       ],
       [
        740,
        260.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        326.0
       ],
       [
        740,
        304.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        326.0
       ],
       [
        740,
        348.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        414.0
       ],
       [
        740,
        392.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        414.0
       ],
       [
        740,
        436.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        502.0
       ],
       [
        740,
        480.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        502.0
       ],
       [
        740,
        524.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        590.0
       ],
       [
        740,
        568.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        590.0
       ],
       [
        740,
        612.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        678.0
       ],
       [
        740,
        656.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        678.0
       ],
       [
        740,
        700.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        194.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        194.0
       ],
       [
        400,
        106.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        106.0
       ],
       [
        570,
        150.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        150.0
       ],
       [
        740,
        172.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        194.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        194.0
       ],
       [
        400,
        282.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        282.0
       ],
       [
        570,
        238.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        238.0
       ],
       [
        740,
        260.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        194.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        194.0
       ],
       [
        400,
        282.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        282.0
       ],
       [
        570,
        326.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        326.0
       ],
       [
        740,
        304.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        546.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        546.0
       ],
       [
        400,
        458.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        458.0
       ],
       [
        570,
        414.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        414.0
       ],
       [
        740,
        436.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        546.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        546.0
       ],
       [
        400,
        458.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        458.0
       ],
       [
        570,
        502.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        502.0
       ],
       [
        740,
        480.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        60,
        370.0
       ],
       [
        230,
        546.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        546.0
       ],
       [
        400,
        634.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        400,
        634.0
       ],
       [
        570,
        590.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        570,
        590.0
       ],
       [
        740,
        568.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "beads",
      "at": [
       230,
       194.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       230,
       546.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       400,
       106.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       400,
       282.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       400,
       458.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       400,
       634.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       62.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       150.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       238.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       326.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       414.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       502.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       590.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       570,
       678.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       40.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       84.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       128.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       172.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       216.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       260.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       304.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       348.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       392.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       436.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       480.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       524.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       568.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       612.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       656.0
      ],
      "g": "a",
      "br": 17,
      "show": 0
     },
     {
      "k": "beads",
      "at": [
       740,
       700.0
      ],
      "g": "A",
      "br": 17,
      "show": 0
     },
     {
      "k": "circle",
      "at": [
       60,
       370.0
      ],
      "r": 12,
      "fill": "#2a2440",
      "text": null,
      "stroke": false,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       810,
       172.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       260.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       304.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       436.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       480.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       568.0
      ],
      "s": "✓",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       200,
       760
      ],
      "s": "a = affected ¼    A = not ¾",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       680,
       760
      ],
      "s": "6 paths with exactly two a",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "4 children → 2⁴ = 16 paths"
    },
    {
     "at": "s4",
     "text": "Exactly two a: 6 paths",
     "kind": "good"
    },
    {
     "at": "s5",
     "text": "Or choose 2 of 4: (4 × 3) ÷ 2 = 6",
     "kind": "note"
    }
   ],
   "from": "s3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step 3: multiply",
   "items": [
    {
     "at": "s6",
     "text": "6 × 9/256 = 54/256"
    },
    {
     "at": "s7",
     "text": "= 27/128 ≈ 21%",
     "kind": "answer"
    }
   ],
   "from": "s6"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Stopping at 9/256 → that's ONE order. Multiply by 6.",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Using ½ → Aa × Aa gives aa with ¼",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 680,
    "parts": [
     {
      "k": "beads",
      "at": [
       450,
       200
      ],
      "g": "???",
      "br": 40,
      "sp": 110,
      "hide": 1
     },
     {
      "k": "label",
      "at": [
       450,
       300
      ],
      "s": "three children",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center",
      "hide": 1
     },
     {
      "k": "label",
      "at": [
       450,
       380
      ],
      "s": "each: aa ¼ · not aa ¾",
      "size": 36,
      "color": "#2a2440",
      "align": "center",
      "hide": 1
     },
     {
      "k": "label",
      "at": [
       450,
       470
      ],
      "s": "exactly one aa?",
      "size": 36,
      "color": "#5f5a70",
      "align": "center",
      "hide": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        325.0
       ],
       [
        320,
        185.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        325.0
       ],
       [
        320,
        465.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        185.0
       ],
       [
        520,
        115.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        185.0
       ],
       [
        520,
        255.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        465.0
       ],
       [
        520,
        395.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        465.0
       ],
       [
        520,
        535.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        115.0
       ],
       [
        720,
        80.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        115.0
       ],
       [
        720,
        150.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        255.0
       ],
       [
        720,
        220.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        255.0
       ],
       [
        720,
        290.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        395.0
       ],
       [
        720,
        360.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        395.0
       ],
       [
        720,
        430.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        535.0
       ],
       [
        720,
        500.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        535.0
       ],
       [
        720,
        570.0
       ]
      ],
      "grow": true,
      "w": 4,
      "color": "#b9b3c8",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        325.0
       ],
       [
        320,
        185.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        185.0
       ],
       [
        520,
        255.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        255.0
       ],
       [
        720,
        290.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        325.0
       ],
       [
        320,
        465.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        465.0
       ],
       [
        520,
        395.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        395.0
       ],
       [
        720,
        430.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        120,
        325.0
       ],
       [
        320,
        465.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        320,
        465.0
       ],
       [
        520,
        535.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "wire",
      "pts": [
       [
        520,
        535.0
       ],
       [
        720,
        500.0
       ]
      ],
      "grow": true,
      "w": 9,
      "color": "#f2b705",
      "show": 1,
      "dur": 1.2
     },
     {
      "k": "beads",
      "at": [
       320,
       185.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       320,
       465.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       520,
       115.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       520,
       255.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       520,
       395.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       520,
       535.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       80.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       150.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       220.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       290.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       360.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       430.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       500.0
      ],
      "g": "a",
      "br": 16,
      "show": 1
     },
     {
      "k": "beads",
      "at": [
       720,
       570.0
      ],
      "g": "A",
      "br": 16,
      "show": 1
     },
     {
      "k": "circle",
      "at": [
       120,
       325.0
      ],
      "r": 12,
      "fill": "#2a2440",
      "text": null,
      "stroke": false,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       290.0
      ],
      "s": "9/64",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       430.0
      ],
      "s": "9/64",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       810,
       500.0
      ],
      "s": "9/64",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       650
      ],
      "s": "3 × 9/64 = 27/64",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Aa × Aa · three children · P(exactly one aa)?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "One order: ¼ × ¾ × ¾ = 9/64"
    },
    {
     "at": "ans2",
     "text": "3 orders → 27/64",
     "kind": "answer"
    }
   ],
   "from": "try"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "P(one order) × number of orders · draw the tree",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
