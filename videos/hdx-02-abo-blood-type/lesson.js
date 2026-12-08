window.LESSON = {
 "title": "Blood Type Detective: An O Baby From A and B Parents",
 "tag": "HEREDITY  ·  PROBLEM 2  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Heredity",
  "big": "GENE LAB",
  "sub": "Free interactive heredity tutorial · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 860,
    "h": 640,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        210,
        140
       ],
       [
        650,
        140
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        140
       ],
       [
        430,
        330
       ]
      ]
     },
     {
      "k": "person",
      "at": [
       210,
       140
      ],
      "sex": "f",
      "st": "un",
      "label": "Mom · type A",
      "g": null,
      "id": "mom"
     },
     {
      "k": "person",
      "at": [
       650,
       140
      ],
      "sex": "m",
      "st": "un",
      "label": "Dad · type B",
      "g": null,
      "id": "dad"
     },
     {
      "k": "person",
      "at": [
       430,
       400
      ],
      "sex": "f",
      "st": "un",
      "label": "Baby · type O",
      "g": null,
      "id": "baby"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Type A mom × type B dad → type O baby?!",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Find: parents' genotypes · P(next child AB) · P(next two both O)",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "items": [
    {
     "at": "strat1",
     "text": "Work BACKWARD from the O baby → parents' hidden alleles. Then FORWARD with a Punnett square.",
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
     "text": "Three alleles: Iᴬ, Iᴮ, i",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Iᴬ and Iᴮ are codominant: IᴬIᴮ = type AB",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "i is recessive: O = ii · A = IᴬIᴬ or Iᴬi",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step 1: work backward",
   "diagram": {
    "w": 860,
    "h": 640,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        210,
        140
       ],
       [
        650,
        140
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        430,
        140
       ],
       [
        430,
        330
       ]
      ]
     },
     {
      "k": "person",
      "at": [
       210,
       140
      ],
      "sex": "f",
      "st": "un",
      "label": "Mom · type A",
      "g": null,
      "id": "mom"
     },
     {
      "k": "person",
      "at": [
       650,
       140
      ],
      "sex": "m",
      "st": "un",
      "label": "Dad · type B",
      "g": null,
      "id": "dad"
     },
     {
      "k": "person",
      "at": [
       430,
       400
      ],
      "sex": "f",
      "st": "un",
      "label": "Baby · type O",
      "g": null,
      "id": "baby"
     },
     {
      "k": "label",
      "at": [
       430,
       510
      ],
      "s": "ii",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       210,
       250
      ],
      "s": "Iᴬi",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       650,
       250
      ],
      "s": "Iᴮi",
      "size": 36,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       600
      ],
      "s": "each parent hides an i",
      "size": 30,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Type O baby = ii → one i from EACH parent",
     "hi": [
      "baby"
     ]
    },
    {
     "at": "s2",
     "text": "Mom = Iᴬi, Dad = Iᴮi",
     "hi": [
      "mom",
      "dad"
     ]
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Step 2: work forward",
   "diagram": {
    "w": 860,
    "h": 640,
    "parts": [
     {
      "k": "rect",
      "at": [
       340,
       40
      ],
      "w": 190,
      "h": 133.0,
      "text": "Iᴬ",
      "fill": "#ece4fb",
      "size": 40,
      "tc": "#6b3fc4",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       530,
       40
      ],
      "w": 190,
      "h": 133.0,
      "text": "i",
      "fill": "#ece4fb",
      "size": 40,
      "tc": "#6b3fc4",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       150,
       173.0
      ],
      "w": 190,
      "h": 190,
      "text": "Iᴮ",
      "fill": "#ece4fb",
      "size": 40,
      "tc": "#6b3fc4",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       150,
       363.0
      ],
      "w": 190,
      "h": 190,
      "text": "i",
      "fill": "#ece4fb",
      "size": 40,
      "tc": "#6b3fc4",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       340,
       173.0
      ],
      "w": 190,
      "h": 190,
      "text": "IᴬIᴮ = AB",
      "fill": "#d7c5f2",
      "size": 34,
      "tc": "#2a2440",
      "id": "b00",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       530,
       173.0
      ],
      "w": 190,
      "h": 190,
      "text": "Iᴮi = B",
      "fill": "#bcd3f5",
      "size": 34,
      "tc": "#2a2440",
      "id": "b01",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       340,
       363.0
      ],
      "w": 190,
      "h": 190,
      "text": "Iᴬi = A",
      "fill": "#f6c1b8",
      "size": 34,
      "tc": "#2a2440",
      "id": "b10",
      "r": 6
     },
     {
      "k": "rect",
      "at": [
       530,
       363.0
      ],
      "w": 190,
      "h": 190,
      "text": "ii = O",
      "fill": "#ffffff",
      "size": 34,
      "tc": "#2a2440",
      "id": "b11",
      "r": 6
     },
     {
      "k": "label",
      "at": [
       435.0,
       600
      ],
      "s": "4 blood types, ¼ each",
      "size": 32,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "Mom (Iᴬ, i) across · Dad (Iᴮ, i) down"
    },
    {
     "at": "s4",
     "text": "AB, B, A, O — one box each",
     "hi": [
      "b00",
      "b01",
      "b10",
      "b11"
     ]
    },
    {
     "at": "s5",
     "text": "P(type AB) = ¼",
     "kind": "answer",
     "hi": [
      "b00"
     ]
    },
    {
     "at": "s6",
     "text": "P(two O children) = ¼ × ¼ = 1/16",
     "hi": [
      "b11"
     ]
    }
   ],
   "from": "s3"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Each birth is a fresh, independent draw from both parents",
     "kind": "good"
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ “A × B can never give O” → it can if both carry i",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ “One O baby makes another O less likely” → each child is a new flip",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Type AB mother × type O father: which blood types, and how likely?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "IᴬIᴮ × ii → Iᴬi or Iᴮi"
    },
    {
     "at": "ans2",
     "text": "Type A ½ · type B ½ · never AB or O",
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
     "text": "O child → both parents carry i. Punnett square → odds. Independent births → multiply.",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
