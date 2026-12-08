window.LESSON = {
 "title": "Design a Logic Circuit",
 "tag": "CIRCUIT LAB  ·  EXPLAINED  ·  STEP BY STEP",
 "cta": {
  "top": "Practice more Circuit Lab",
  "big": "LOGIC LAB",
  "sub": "Free interactive games · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "items": [
    {
     "at": "hook",
     "text": "Rule in words → truth table → gates",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Alarm: door open while armed, OR panic button",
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
     "text": "Name inputs · write the rule · truth table · draw gates",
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
     "text": "D = door open · A = armed · P = panic · Y = alarm",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "“and” → AND gate · “or” → OR gate",
     "kind": "good"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The truth table",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "table",
      "at": [
       130,
       10
      ],
      "rows": [
       [
        "D",
        "A",
        "P",
        "Y"
       ],
       [
        0,
        0,
        0,
        0
       ],
       [
        0,
        0,
        1,
        1
       ],
       [
        0,
        1,
        0,
        0
       ],
       [
        0,
        1,
        1,
        1
       ],
       [
        1,
        0,
        0,
        0
       ],
       [
        1,
        0,
        1,
        1
       ],
       [
        1,
        1,
        0,
        1
       ],
       [
        1,
        1,
        1,
        1
       ]
      ],
      "cw": 150,
      "ch": 54,
      "head": true,
      "size": 28
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Y = (D AND A) OR P",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "P = 1 → alarm (4 rows)",
     "kind": "bullet",
     "hi": [
      "row2",
      "row4",
      "row6",
      "row8"
     ]
    },
    {
     "at": "s3",
     "text": "D = A = 1, P = 0 → alarm · 5 rows in all",
     "kind": "answer",
     "hi": [
      "row7"
     ]
    }
   ],
   "from": "s1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "The gates",
   "diagram": {
    "w": 860,
    "h": 470,
    "parts": [
     {
      "k": "label",
      "at": [
       60,
       130
      ],
      "s": "D",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       60,
       230
      ],
      "s": "A",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       60,
       380
      ],
      "s": "P",
      "size": 36,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        125
       ],
       [
        342,
        125
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        225
       ],
       [
        190,
        225
       ],
       [
        190,
        175
       ],
       [
        342,
        175
       ]
      ]
     },
     {
      "k": "gate",
      "at": [
       400,
       150
      ],
      "type": "AND",
      "id": "g1",
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        445,
        150
       ],
       [
        560,
        150
       ],
       [
        560,
        225
       ],
       [
        592,
        225
       ]
      ],
      "show": 0
     },
     {
      "k": "wire",
      "pts": [
       [
        80,
        375
       ],
       [
        560,
        375
       ],
       [
        560,
        275
       ],
       [
        592,
        275
       ]
      ],
      "show": 1
     },
     {
      "k": "gate",
      "at": [
       650,
       250
      ],
      "type": "OR",
      "id": "g2",
      "show": 1
     },
     {
      "k": "wire",
      "pts": [
       [
        700,
        250
       ],
       [
        790,
        250
       ]
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       800,
       260
      ],
      "s": "Y",
      "size": 36,
      "color": "#1a7f4b",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       400,
       60
      ],
      "s": "door AND armed",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       650,
       340
      ],
      "s": "… OR panic",
      "size": 26,
      "color": "#5f5a70",
      "align": "center",
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "s4",
     "text": "D, A → AND · then with P → OR → Y",
     "kind": "answer"
    },
    {
     "at": "why",
     "text": "Words map straight onto gates",
     "kind": "good"
    }
   ],
   "from": "s4"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Only check the expected rows   ✓ check every row",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "table",
      "at": [
       170,
       10
      ],
      "rows": [
       [
        "A",
        "B",
        "C",
        "Y"
       ],
       [
        0,
        0,
        0,
        "?"
       ],
       [
        0,
        0,
        1,
        "?"
       ],
       [
        0,
        1,
        0,
        "?"
       ],
       [
        0,
        1,
        1,
        "?"
       ],
       [
        1,
        0,
        0,
        "?"
       ],
       [
        1,
        0,
        1,
        "?"
       ],
       [
        1,
        1,
        0,
        "?"
       ],
       [
        1,
        1,
        1,
        "?"
       ]
      ],
      "cw": 130,
      "ch": 54,
      "head": true,
      "size": 28,
      "hide": 1
     },
     {
      "k": "table",
      "at": [
       170,
       10
      ],
      "rows": [
       [
        "A",
        "B",
        "C",
        "Y"
       ],
       [
        0,
        0,
        0,
        0
       ],
       [
        0,
        0,
        1,
        0
       ],
       [
        0,
        1,
        0,
        0
       ],
       [
        0,
        1,
        1,
        1
       ],
       [
        1,
        0,
        0,
        0
       ],
       [
        1,
        0,
        1,
        1
       ],
       [
        1,
        1,
        0,
        1
       ],
       [
        1,
        1,
        1,
        1
       ]
      ],
      "cw": 130,
      "ch": 54,
      "head": true,
      "size": 28,
      "show": 1
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Majority of three judges → how many rows light it?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "4 rows",
     "kind": "answer",
     "hi": [
      "row4",
      "row6",
      "row7",
      "row8"
     ]
    },
    {
     "at": "ans2",
     "text": "Y = AB + BC + AC",
     "kind": "eq"
    }
   ],
   "from": "try"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "Words → expression → truth table → gates",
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
