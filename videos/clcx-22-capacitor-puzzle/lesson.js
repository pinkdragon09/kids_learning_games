window.LESSON = {
 "title": "Build Exactly 5.5 Farads: A Capacitor Puzzle",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 22  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 860,
    "h": 300,
    "parts": [
     {
      "k": "rect",
      "at": [
       40,
       100
      ],
      "w": 140,
      "h": 100,
      "text": "1 F",
      "fill": "#ffffff",
      "size": 40,
      "tc": "#6b3fc4",
      "id": "c1"
     },
     {
      "k": "rect",
      "at": [
       200,
       100
      ],
      "w": 140,
      "h": 100,
      "text": "2 F",
      "fill": "#ffffff",
      "size": 40,
      "tc": "#6b3fc4",
      "id": "c2"
     },
     {
      "k": "rect",
      "at": [
       360,
       100
      ],
      "w": 140,
      "h": 100,
      "text": "3 F",
      "fill": "#ffffff",
      "size": 40,
      "tc": "#6b3fc4",
      "id": "c3"
     },
     {
      "k": "rect",
      "at": [
       520,
       100
      ],
      "w": 140,
      "h": 100,
      "text": "4 F",
      "fill": "#ffffff",
      "size": 40,
      "tc": "#6b3fc4",
      "id": "c4"
     },
     {
      "k": "rect",
      "at": [
       680,
       100
      ],
      "w": 140,
      "h": 100,
      "text": "6 F",
      "fill": "#ffffff",
      "size": 40,
      "tc": "#6b3fc4",
      "id": "c6"
     }
    ]
   },
   "wide": true,
   "items": [
    {
     "at": "hook",
     "text": "Use exactly FOUR of these to build exactly 5.5 F",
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
     "text": "The ½ must come from a SERIES pair · the rest go in parallel",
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
     "text": "Parallel: C = C₁ + C₂ (just add)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Series pair: C = C₁C₂ ÷ (C₁ + C₂)",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "A series pair is smaller than either one",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "One series pair + two in parallel",
   "diagram": {
    "w": 760,
    "h": 520,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        100,
        60
       ],
       [
        680,
        60
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        100,
        460
       ],
       [
        680,
        460
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       60,
       60
      ],
      "s": "A",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "label",
      "at": [
       60,
       460
      ],
      "s": "B",
      "size": 34,
      "align": "center",
      "color": "#6b3fc4"
     },
     {
      "k": "C",
      "id": "C2",
      "a": [
       200,
       60
      ],
      "b": [
       200,
       260
      ],
      "label": "2 F",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "C",
      "id": "C6",
      "a": [
       200,
       260
      ],
      "b": [
       200,
       460
      ],
      "label": "6 F",
      "labelOff": [
       -50,
       0
      ]
     },
     {
      "k": "C",
      "id": "C1",
      "a": [
       440,
       60
      ],
      "b": [
       440,
       460
      ],
      "label": "1 F",
      "labelOff": [
       50,
       0
      ],
      "show": 2
     },
     {
      "k": "C",
      "id": "C3",
      "a": [
       620,
       60
      ],
      "b": [
       620,
       460
      ],
      "label": "3 F",
      "labelOff": [
       50,
       0
      ],
      "show": 2
     },
     {
      "k": "label",
      "at": [
       200,
       500
      ],
      "s": "series pair: 1.5 F",
      "size": 26,
      "align": "center",
      "color": "#1a7f4b",
      "show": 1
     },
     {
      "k": "dot",
      "at": [
       200,
       60
      ]
     },
     {
      "k": "dot",
      "at": [
       200,
       460
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Whole numbers can't make ½ → need a series pair"
    },
    {
     "at": "s2",
     "text": "2 F series 6 F = 12 ÷ 8 = 1.5 F",
     "hi": [
      "C2",
      "C6"
     ]
    },
    {
     "at": "s3",
     "text": "Still need 5.5 − 1.5 = 4 F from {1, 3, 4}"
    },
    {
     "at": "s4",
     "text": "1 F + 3 F = 4 F, in parallel",
     "hi": [
      "C1",
      "C3"
     ]
    },
    {
     "at": "s5",
     "text": "1.5 + 1 + 3 = 5.5 F ✓",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why",
     "text": "Other pairs: 3 & 6 → 2 F, 4 & 6 → 2.4 F … none of them reaches exactly 5.5",
     "kind": "bullet"
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Capacitors combine like resistors   ✓ the OPPOSITE way",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 2 F series 6 F = 8 F   ✓ 1.5 F",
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
     "text": "Use exactly THREE of the same capacitors to build 4.5 F",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Need ½ → series pair: 2 F & 6 F → 1.5 F"
    },
    {
     "at": "ans2",
     "text": "(2 F series 6 F) || 3 F = 4.5 F",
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
     "text": "Parallel adds · series pair = product ÷ sum · fractions point to the series pair",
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
