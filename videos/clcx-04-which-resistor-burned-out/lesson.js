window.LESSON = {
 "title": "Which Resistor Burned Out? Test Every Suspect",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 4  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 680,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        280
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
      "id": "R1",
      "a": [
       160,
       40
      ],
      "b": [
       340,
       40
      ],
      "label": "R1 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        40
       ],
       [
        600,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       280
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       600,
       40
      ],
      "b": [
       600,
       280
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        600,
        280
       ],
       [
        60,
        280
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       100
      ],
      "b": [
       60,
       220
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       280
      ]
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "One resistor burned out: 1.33 A → 1.00 A. Which one?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "12 V · R1 = 6 Ω · R2 || R3, 6 Ω each",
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
     "text": "Test every suspect: open each resistor in turn",
     "kind": "good"
    },
    {
     "at": "strat2",
     "text": "Compare each new current with the clue: 1 A",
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
     "text": "Burned out = open circuit: no current through it",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Series: add · two equal in parallel: half",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Ohm's law: I = V ÷ R_total",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Test each suspect",
   "diagram": {
    "w": 680,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        280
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
      "id": "R1",
      "a": [
       160,
       40
      ],
      "b": [
       340,
       40
      ],
      "label": "R1 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        40
       ],
       [
        600,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       280
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       600,
       40
      ],
      "b": [
       600,
       280
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        600,
        280
       ],
       [
        60,
        280
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       100
      ],
      "b": [
       60,
       220
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       280
      ]
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Normal: 6 || 6 = 3 Ω → 6 + 3 = 9 Ω",
     "hi": [
      "R2",
      "R3"
     ]
    },
    {
     "at": "s2",
     "text": "I = 12 ÷ 9 = 1.33 A ✓ (the start)"
    },
    {
     "at": "s3",
     "text": "R1 open → loop broken → 0 A ✗",
     "hi": [
      "R1"
     ],
     "notes": [
      [
       250,
       110,
       "OPEN",
       "#b3402e"
      ]
     ]
    },
    {
     "at": "s4",
     "text": "R2 open → R1 + R3 = 12 Ω",
     "hi": [
      "R2"
     ],
     "notes": [
      [
       360,
       160,
       "OPEN",
       "#b3402e"
      ]
     ]
    },
    {
     "at": "s5",
     "text": "I = 12 ÷ 12 = 1 A ✓"
    },
    {
     "at": "s6",
     "text": "R3 open → same by symmetry → 1 A ✓",
     "hi": [
      "R3"
     ]
    },
    {
     "at": "s7",
     "text": "R2 or R3 (can't tell which)",
     "kind": "answer"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "diagram": {
    "w": 680,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        280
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
      "id": "R1",
      "a": [
       160,
       40
      ],
      "b": [
       340,
       40
      ],
      "label": "R1 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        40
       ],
       [
        600,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       280
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       600,
       40
      ],
      "b": [
       600,
       280
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        600,
        280
       ],
       [
        60,
        280
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       100
      ],
      "b": [
       60,
       220
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       280
      ]
     }
    ]
   },
   "items": [
    {
     "at": "why",
     "text": "R2 and R3 are identical and join the same two points: the battery can't tell them apart",
     "kind": "good",
     "hi": [
      "R2",
      "R3"
     ]
    }
   ],
   "from": "why"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Open = 0 Ω   ✓ Open = ∞ Ω (no current)",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Lose a branch → more current   ✓ R_total up → I down",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 680,
    "h": 320,
    "parts": [
     {
      "k": "wire",
      "pts": [
       [
        60,
        280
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
      "id": "R1",
      "a": [
       160,
       40
      ],
      "b": [
       340,
       40
      ],
      "label": "R1 6 Ω"
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        40
       ],
       [
        600,
        40
       ]
      ]
     },
     {
      "k": "R",
      "id": "R2",
      "a": [
       440,
       40
      ],
      "b": [
       440,
       280
      ],
      "label": "R2 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "R",
      "id": "R3",
      "a": [
       600,
       40
      ],
      "b": [
       600,
       280
      ],
      "label": "R3 6 Ω",
      "labelOff": [
       40,
       0
      ]
     },
     {
      "k": "wire",
      "pts": [
       [
        600,
        280
       ],
       [
        60,
        280
       ]
      ]
     },
     {
      "k": "bat",
      "a": [
       60,
       100
      ],
      "b": [
       60,
       220
      ],
      "label": "12 V",
      "labelOff": [
       -40,
       0
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       40
      ]
     },
     {
      "k": "dot",
      "at": [
       440,
       280
      ]
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "A resistor SHORTS (acts like a wire). The current jumps to 2 A. Which one?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "R1 shorted → 3 Ω → 4 A ✗"
    },
    {
     "at": "ans2",
     "text": "R2 or R3 shorted → 6 Ω → 2 A",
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
     "text": "Test each suspect · open = ∞ Ω, short = 0 Ω · compare with the clue",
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
