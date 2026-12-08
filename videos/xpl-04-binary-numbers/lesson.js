window.LESSON = {
 "title": "How to Count in Binary, Step by Step",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "WHAT WE'LL LEARN",
   "items": [
    {
     "at": "hook",
     "text": "Only 0 and 1. What number is 1101? How does a computer add?",
     "kind": "bullet"
    },
    {
     "at": "goal",
     "text": "Place values · read binary · write binary · add with carries",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "label",
      "at": [
       138,
       60
      ],
      "s": "1000",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       318,
       60
      ],
      "s": "100",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       498,
       60
      ],
      "s": "10",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       678,
       60
      ],
      "s": "1",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       430,
       130
      ],
      "s": "base 10: × 10 each place",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       138,
       260
      ],
      "s": "8",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       318,
       260
      ],
      "s": "4",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       498,
       260
      ],
      "s": "2",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       678,
       260
      ],
      "s": "1",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       330
      ],
      "s": "base 2: × 2 each place",
      "size": 30,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       170,
       400
      ],
      "w": 110,
      "h": 90,
      "text": "1",
      "fill": "#1d1a2b",
      "size": 46,
      "tc": "#ffffff",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       310,
       400
      ],
      "w": 110,
      "h": 90,
      "text": "0",
      "fill": "#ffffff",
      "size": 46,
      "tc": "#2a2440",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       450,
       400
      ],
      "w": 110,
      "h": 90,
      "text": "1",
      "fill": "#1d1a2b",
      "size": 46,
      "tc": "#ffffff",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       590,
       400
      ],
      "w": 110,
      "h": 90,
      "text": "0",
      "fill": "#ffffff",
      "size": 46,
      "tc": "#2a2440",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       430,
       510
      ],
      "s": "bit = 0 or 1 · off or on",
      "size": 28,
      "color": "#5f5a70",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "Base 10: each place × 10 → 1, 10, 100, 1000",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Base 2: each place × 2 → 1, 2, 4, 8, 16 …",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "A bit is 0 or 1: off or on",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "STEP BY STEP",
   "head": "Read it, then write it",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "label",
      "at": [
       198,
       50
      ],
      "s": "8",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       348,
       50
      ],
      "s": "4",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       498,
       50
      ],
      "s": "2",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       648,
       50
      ],
      "s": "1",
      "size": 40,
      "color": "#1a7f4b",
      "align": "center"
     },
     {
      "k": "rect",
      "at": [
       140,
       90
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440",
      "id": "b8"
     },
     {
      "k": "rect",
      "at": [
       290,
       90
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440",
      "id": "b4"
     },
     {
      "k": "rect",
      "at": [
       440,
       90
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440",
      "id": "b2"
     },
     {
      "k": "rect",
      "at": [
       590,
       90
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440",
      "id": "b1"
     },
     {
      "k": "label",
      "at": [
       430,
       310
      ],
      "s": "8 + 4 + 0 + 1 = 13",
      "size": 52,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       430,
       400
      ],
      "s": "11 = 8 + 2 + 1",
      "size": 40,
      "color": "#2a2440",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       430,
       470
      ],
      "s": "→ 1 0 1 1",
      "size": 46,
      "color": "#1a7f4b",
      "align": "center",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Place values over 1101: 8, 4, 2, 1"
    },
    {
     "at": "s2",
     "text": "8 + 4 + 0 + 1 = 13",
     "kind": "answer",
     "hi": [
      "b8",
      "b4",
      "b1"
     ]
    },
    {
     "at": "s3",
     "text": "Write 11: 8 fits → 11 − 8 = 3"
    },
    {
     "at": "s4",
     "text": "4 ✗ · 2 ✓ (1 left) · 1 ✓ → 1011",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "STEP BY STEP",
   "head": "Add 5 + 3, right to left",
   "diagram": {
    "w": 860,
    "h": 620,
    "parts": [
     {
      "k": "label",
      "at": [
       70,
       70
      ],
      "s": "carry",
      "size": 30,
      "color": "#b3402e",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       490,
       70
      ],
      "s": "1",
      "size": 42,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       340,
       70
      ],
      "s": "1",
      "size": 42,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       190,
       70
      ],
      "s": "1",
      "size": 42,
      "color": "#b3402e",
      "align": "center",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       70,
       175
      ],
      "s": "5",
      "size": 40,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "rect",
      "at": [
       130,
       120
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       280,
       120
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       430,
       120
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       580,
       120
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "label",
      "at": [
       70,
       305
      ],
      "s": "+ 3",
      "size": 40,
      "color": "#5f5a70",
      "align": "right"
     },
     {
      "k": "rect",
      "at": [
       130,
       250
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       280,
       250
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       430,
       250
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "rect",
      "at": [
       580,
       250
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#ffffff",
      "size": 54,
      "tc": "#2a2440"
     },
     {
      "k": "wire",
      "pts": [
       [
        130,
        395
       ],
       [
        720,
        395
       ]
      ],
      "w": 6
     },
     {
      "k": "rect",
      "at": [
       580,
       420
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#e1f3e8",
      "size": 54,
      "tc": "#1a7f4b",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       430,
       420
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#e1f3e8",
      "size": 54,
      "tc": "#1a7f4b",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       280,
       420
      ],
      "w": 136,
      "h": 136,
      "text": "0",
      "fill": "#e1f3e8",
      "size": 54,
      "tc": "#1a7f4b",
      "show": 3
     },
     {
      "k": "rect",
      "at": [
       130,
       420
      ],
      "w": 136,
      "h": 136,
      "text": "1",
      "fill": "#e1f3e8",
      "size": 54,
      "tc": "#1a7f4b",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       430,
       600
      ],
      "s": "1000 = 8 ✓",
      "size": 40,
      "color": "#6b3fc4",
      "align": "center",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s5",
     "text": "0101 + 0011, start at the right"
    },
    {
     "at": "s6",
     "text": "1 + 1 = 10 → write 0, carry 1"
    },
    {
     "at": "s7",
     "text": "0 + 1 + 1 = 10 → write 0, carry 1"
    },
    {
     "at": "s8",
     "text": "1 + 0 + 1 = 10 → 0, carry 1 → 1000 = 8",
     "kind": "answer"
    }
   ],
   "from": "s5"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why",
     "text": "Two states (switch, transistor, magnet) are easy to store and to tell apart",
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
     "text": "✗ Ones place on the left   ✓ ones place is on the RIGHT",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ 1 + 1 = 2   ✓ 1 + 1 = 10 (write 0, carry 1)",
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
     "text": "What is 10110 in normal numbers?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Places 16, 8, 4, 2, 1 → 16 + 4 + 2"
    },
    {
     "at": "ans2",
     "text": "= 22",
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
     "text": "Each place × 2 · read: add the places with a 1 · add: right to left, carry at 2",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "from": "cta",
   "items": []
  }
 ]
};
