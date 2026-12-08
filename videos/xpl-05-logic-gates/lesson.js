window.LESSON = {
 "title": "Logic Gates and Truth Tables, Step by Step",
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
     "text": "Logic gates: the tiny switches inside every computer",
     "kind": "bullet"
    },
    {
     "at": "hook",
     "text": "Four gates · truth tables · combine gates to solve a circuit",
     "kind": "good",
     "frac": 0.6
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEAS",
   "items": [
    {
     "at": "k1",
     "text": "1 = on (true) · 0 = off (false)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Truth table: every input → its output (2 inputs = 4 rows)",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "STEP BY STEP",
   "head": "The AND gate",
   "diagram": {
    "w": 860,
    "h": 600,
    "parts": [
     {
      "k": "gate",
      "at": [
       430,
       110
      ],
      "type": "AND"
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        85
       ],
       [
        380,
        85
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        135
       ],
       [
        380,
        135
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        640,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       205,
       85
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       205,
       135
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "table",
      "at": [
       180,
       230
      ],
      "cw": 170,
      "ch": 66,
      "head": true,
      "size": 38,
      "rows": [
       [
        "A",
        "B",
        "AND"
       ],
       [
        0,
        0,
        0
       ],
       [
        0,
        1,
        0
       ],
       [
        1,
        0,
        0
       ],
       [
        1,
        1,
        1
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "AND: 1 only when A AND B are both 1"
    },
    {
     "at": "s2",
     "text": "00 → 0 · 01 → 0 · 10 → 0 · 11 → 1",
     "hi": [
      "row4"
     ]
    }
   ],
   "from": "s1"
  },
  {
   "section": "STEP BY STEP",
   "head": "The OR gate",
   "diagram": {
    "w": 860,
    "h": 600,
    "parts": [
     {
      "k": "gate",
      "at": [
       430,
       110
      ],
      "type": "OR"
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        85
       ],
       [
        380,
        85
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        135
       ],
       [
        380,
        135
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        640,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       205,
       85
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       205,
       135
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "table",
      "at": [
       180,
       230
      ],
      "cw": 170,
      "ch": 66,
      "head": true,
      "size": 38,
      "rows": [
       [
        "A",
        "B",
        "OR"
       ],
       [
        0,
        0,
        0
       ],
       [
        0,
        1,
        1
       ],
       [
        1,
        0,
        1
       ],
       [
        1,
        1,
        1
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s3",
     "text": "OR: 1 when A or B (or both) is 1"
    },
    {
     "at": "s4",
     "text": "00 → 0 · every other row → 1",
     "hi": [
      "row2",
      "row3",
      "row4"
     ]
    }
   ],
   "from": "s3"
  },
  {
   "section": "STEP BY STEP",
   "head": "The NOT gate",
   "diagram": {
    "w": 860,
    "h": 450,
    "parts": [
     {
      "k": "gate",
      "at": [
       430,
       110
      ],
      "type": "NOT"
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        110
       ],
       [
        390,
        110
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        480,
        110
       ],
       [
        640,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       205,
       110
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "table",
      "at": [
       260,
       230
      ],
      "cw": 170,
      "ch": 66,
      "head": true,
      "size": 38,
      "rows": [
       [
        "A",
        "NOT A"
       ],
       [
        0,
        1
       ],
       [
        1,
        0
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s5",
     "text": "NOT: one input, flips it: 0 → 1, 1 → 0",
     "hi": [
      "row1",
      "row2"
     ]
    }
   ],
   "from": "s5"
  },
  {
   "section": "STEP BY STEP",
   "head": "The NAND gate",
   "diagram": {
    "w": 860,
    "h": 600,
    "parts": [
     {
      "k": "gate",
      "at": [
       430,
       110
      ],
      "type": "NAND"
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        85
       ],
       [
        380,
        85
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        230,
        135
       ],
       [
        380,
        135
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        500,
        110
       ],
       [
        640,
        110
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       205,
       85
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       205,
       135
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "table",
      "at": [
       180,
       230
      ],
      "cw": 170,
      "ch": 66,
      "head": true,
      "size": 38,
      "rows": [
       [
        "A",
        "B",
        "NAND"
       ],
       [
        0,
        0,
        1
       ],
       [
        0,
        1,
        1
       ],
       [
        1,
        0,
        1
       ],
       [
        1,
        1,
        0
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s6",
     "text": "NAND = NOT AND: 0 only for 1, 1",
     "hi": [
      "row4"
     ]
    },
    {
     "at": "s7",
     "text": "Any circuit can be built from NAND gates alone!",
     "kind": "good"
    }
   ],
   "from": "s6"
  },
  {
   "section": "WORKED EXAMPLE",
   "head": "Combine three gates",
   "diagram": {
    "w": 860,
    "h": 470,
    "parts": [
     {
      "k": "gate",
      "at": [
       300,
       140
      ],
      "type": "AND",
      "id": "g_and"
     },
     {
      "k": "gate",
      "at": [
       300,
       360
      ],
      "type": "NOT",
      "id": "g_not"
     },
     {
      "k": "gate",
      "at": [
       610,
       250
      ],
      "type": "OR",
      "id": "g_or"
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        115
       ],
       [
        250,
        115
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        165
       ],
       [
        250,
        165
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        360
       ],
       [
        260,
        360
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        345,
        140
       ],
       [
        470,
        140
       ],
       [
        470,
        228
       ],
       [
        565,
        228
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        354,
        360
       ],
       [
        470,
        360
       ],
       [
        470,
        272
       ],
       [
        565,
        272
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
        250
       ],
       [
        780,
        250
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       90,
       115
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       90,
       165
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       90,
       360
      ],
      "s": "C",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       810,
       250
      ],
      "s": "Y",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       160,
       92
      ],
      "s": "1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       160,
       190
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       160,
       335
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       410,
       115
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       410,
       335
      ],
      "s": "1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       740,
       225
      ],
      "s": "1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "ex1",
     "text": "A, B → AND · C → NOT · both → OR"
    },
    {
     "at": "ex2",
     "text": "A = 1, B = 0, C = 0 → AND gives 0",
     "hi": [
      "g_and"
     ]
    },
    {
     "at": "ex3",
     "text": "NOT 0 = 1 → OR(0, 1) = 1",
     "kind": "answer",
     "hi": [
      "g_not",
      "g_or"
     ]
    }
   ],
   "from": "ex1"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why",
     "text": "NAND(A, A) = NOT A · NOT + NAND → AND and OR · so NAND builds everything",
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
     "text": "✗ OR = only one of them   ✓ OR(1, 1) = 1",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Mixing up AND and NAND   ✓ NAND flips every row",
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
    "h": 470,
    "parts": [
     {
      "k": "gate",
      "at": [
       300,
       140
      ],
      "type": "AND",
      "id": "g_and"
     },
     {
      "k": "gate",
      "at": [
       300,
       360
      ],
      "type": "NOT",
      "id": "g_not"
     },
     {
      "k": "gate",
      "at": [
       610,
       250
      ],
      "type": "OR",
      "id": "g_or"
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        115
       ],
       [
        250,
        115
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        165
       ],
       [
        250,
        165
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        110,
        360
       ],
       [
        260,
        360
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        345,
        140
       ],
       [
        470,
        140
       ],
       [
        470,
        228
       ],
       [
        565,
        228
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        354,
        360
       ],
       [
        470,
        360
       ],
       [
        470,
        272
       ],
       [
        565,
        272
       ]
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        660,
        250
       ],
       [
        780,
        250
       ]
      ]
     },
     {
      "k": "label",
      "at": [
       90,
       115
      ],
      "s": "A",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       90,
       165
      ],
      "s": "B",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       90,
       360
      ],
      "s": "C",
      "size": 32,
      "color": "#6b3fc4",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       810,
       250
      ],
      "s": "Y",
      "size": 34,
      "color": "#6b3fc4",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       160,
       92
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       160,
       190
      ],
      "s": "1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       160,
       335
      ],
      "s": "1",
      "size": 34,
      "color": "#1a7f4b",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       410,
       115
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       410,
       335
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       740,
       225
      ],
      "s": "0",
      "size": 34,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Same circuit: A = 0, B = 1, C = 1. Output Y?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "AND(0, 1) = 0 · NOT 1 = 0"
    },
    {
     "at": "ans2",
     "text": "OR(0, 0) = 0 → Y = 0",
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
     "text": "AND both · OR at least one · NOT flips · NAND = opposite of AND · work inputs → output",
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
