window.LESSON = {
 "title": "The Infinite Resistor Ladder (and the Golden Ratio)",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 10  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 10",
   "diagram": {
    "w": 900,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        760,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        260
       ],
       [
        760,
        260
       ]
      ]
     },
     {
      "k": "R",
      "id": "a",
      "a": [
       140,
       60
      ],
      "b": [
       140,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ]
     },
     {
      "k": "R",
      "id": "s1",
      "a": [
       200,
       60
      ],
      "b": [
       320,
       60
      ],
      "label": "2"
     },
     {
      "k": "R",
      "id": "b",
      "a": [
       360,
       60
      ],
      "b": [
       360,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 0
     },
     {
      "k": "R",
      "id": "s2",
      "a": [
       420,
       60
      ],
      "b": [
       540,
       60
      ],
      "label": "2",
      "show": 1
     },
     {
      "k": "R",
      "id": "c",
      "a": [
       580,
       60
      ],
      "b": [
       580,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       820,
       160
      ],
      "s": "…",
      "size": 70,
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       56,
       160
      ],
      "s": "R →",
      "size": 30,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       140,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       140,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       260
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Infinite ladder of 2 Ω resistors: what is R?",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "diagram": {
    "w": 900,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        760,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        260
       ],
       [
        760,
        260
       ]
      ]
     },
     {
      "k": "R",
      "id": "a",
      "a": [
       140,
       60
      ],
      "b": [
       140,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ]
     },
     {
      "k": "R",
      "id": "s1",
      "a": [
       200,
       60
      ],
      "b": [
       320,
       60
      ],
      "label": "2"
     },
     {
      "k": "R",
      "id": "b",
      "a": [
       360,
       60
      ],
      "b": [
       360,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 0
     },
     {
      "k": "R",
      "id": "s2",
      "a": [
       420,
       60
      ],
      "b": [
       540,
       60
      ],
      "label": "2",
      "show": 1
     },
     {
      "k": "R",
      "id": "c",
      "a": [
       580,
       60
      ],
      "b": [
       580,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       820,
       160
      ],
      "s": "…",
      "size": 70,
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       56,
       160
      ],
      "s": "R →",
      "size": 30,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       140,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       140,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       260
      ]
     }
    ]
   },
   "items": [
    {
     "at": "idea1",
     "text": "Each stage: series 2 Ω, then 2 Ω across",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "A parallel resistor always LOWERS the total",
     "kind": "good"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Build it stage by stage",
   "diagram": {
    "w": 900,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        760,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        260
       ],
       [
        760,
        260
       ]
      ]
     },
     {
      "k": "R",
      "id": "a",
      "a": [
       140,
       60
      ],
      "b": [
       140,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ]
     },
     {
      "k": "R",
      "id": "s1",
      "a": [
       200,
       60
      ],
      "b": [
       320,
       60
      ],
      "label": "2"
     },
     {
      "k": "R",
      "id": "b",
      "a": [
       360,
       60
      ],
      "b": [
       360,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 0
     },
     {
      "k": "R",
      "id": "s2",
      "a": [
       420,
       60
      ],
      "b": [
       540,
       60
      ],
      "label": "2",
      "show": 1
     },
     {
      "k": "R",
      "id": "c",
      "a": [
       580,
       60
      ],
      "b": [
       580,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       820,
       160
      ],
      "s": "…",
      "size": 70,
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       56,
       160
      ],
      "s": "R →",
      "size": 30,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       140,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       140,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       260
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "R₁ = 2 Ω",
     "hi": [
      "a"
     ]
    },
    {
     "at": "s2",
     "text": "R₂ = 2 || (2 + 2) = 8/6 ≈ 1.333 Ω",
     "hi": [
      "s1",
      "b"
     ]
    },
    {
     "at": "s3",
     "text": "R₃ = 2 || (2 + 1.333) = 1.25 Ω",
     "hi": [
      "s2",
      "c"
     ]
    },
    {
     "at": "s4",
     "text": "R₄ ≈ 1.238 Ω  … settling down",
     "kind": "good"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The infinite trick",
   "diagram": {
    "w": 700,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        560,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        260
       ],
       [
        560,
        260
       ]
      ]
     },
     {
      "k": "R",
      "id": "a",
      "a": [
       180,
       60
      ],
      "b": [
       180,
       260
      ],
      "label": "2 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "R",
      "id": "s",
      "a": [
       260,
       60
      ],
      "b": [
       420,
       60
      ],
      "label": "2 Ω"
     },
     {
      "k": "rect",
      "id": "box",
      "at": [
       480,
       90
      ],
      "w": 160,
      "h": 140,
      "fill": "#ece4fb",
      "text": "R",
      "size": 60
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        60
       ],
       [
        560,
        90
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        560,
        230
       ],
       [
        560,
        260
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       40,
       160
      ],
      "s": "R →",
      "size": 32,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       180,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       180,
       260
      ]
     }
    ]
   },
   "items": [
    {
     "at": "t1",
     "text": "One more stage in front changes nothing",
     "kind": "bullet",
     "hi": [
      "box"
     ]
    },
    {
     "at": "t2",
     "text": "R = 2 || (2 + R)",
     "hi": [
      "a",
      "s",
      "box"
     ]
    },
    {
     "at": "t3",
     "text": "R = 2(2 + R) / (4 + R)"
    },
    {
     "at": "t4",
     "text": "R² + 4R = 4 + 2R"
    },
    {
     "at": "t5",
     "text": "R² + 2R − 4 = 0"
    },
    {
     "at": "t6",
     "text": "R = −1 ± √5"
    },
    {
     "at": "t7",
     "text": "R = √5 − 1 ≈ 1.236 Ω",
     "kind": "answer"
    }
   ],
   "from": "t1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "R / 2 = (√5 − 1)/2 = 0.618 = 1/φ  (golden ratio φ = 1.618)",
     "kind": "good"
    },
    {
     "at": "why2",
     "text": "Stages: 2 → 1.333 → 1.25 → 1.238 → … → 1.236",
     "kind": "bullet"
    }
   ],
   "from": "why1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Infinite resistors ≠ infinite resistance",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Keeping the negative root (−1 − √5 < 0)",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "diagram": {
    "w": 900,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        80,
        60
       ],
       [
        760,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        260
       ],
       [
        760,
        260
       ]
      ]
     },
     {
      "k": "R",
      "id": "a",
      "a": [
       140,
       60
      ],
      "b": [
       140,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ]
     },
     {
      "k": "R",
      "id": "s1",
      "a": [
       200,
       60
      ],
      "b": [
       320,
       60
      ],
      "label": "2"
     },
     {
      "k": "R",
      "id": "b",
      "a": [
       360,
       60
      ],
      "b": [
       360,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 0
     },
     {
      "k": "R",
      "id": "s2",
      "a": [
       420,
       60
      ],
      "b": [
       540,
       60
      ],
      "label": "2",
      "show": 1
     },
     {
      "k": "R",
      "id": "c",
      "a": [
       580,
       60
      ],
      "b": [
       580,
       260
      ],
      "label": "2",
      "labelOff": [
       32,
       0
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       820,
       160
      ],
      "s": "…",
      "size": 70,
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       56,
       160
      ],
      "s": "R →",
      "size": 30,
      "align": "center"
     },
     {
      "k": "dot",
      "at": [
       140,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       140,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       360,
       260
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       580,
       260
      ]
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Same ladder, every resistor 6 Ω. What does R approach?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "All resistances × 3 → R × 3"
    },
    {
     "at": "ans2",
     "text": "R = 3(√5 − 1) ≈ 3.71 Ω",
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
     "text": "Infinite pattern: one more piece changes nothing → write the equation → solve",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "items": [],
   "from": "cta"
  }
 ]
};
