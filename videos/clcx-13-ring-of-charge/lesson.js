window.LESSON = {
 "title": "The Electric Field of a Ring of Charge",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 13  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 13",
   "diagram": {
    "w": 820,
    "h": 440,
    "parts": [
     {
      "k": "ellipse",
      "at": [
       200,
       220
      ],
      "rx": 46,
      "ry": 170,
      "stroke": "#b3402e",
      "lw": 12
     },
     {
      "k": "arrow",
      "a": [
       40,
       220
      ],
      "b": [
       790,
       220
      ],
      "color": "#9a94ab"
     },
     {
      "k": "label",
      "at": [
       200,
       420
      ],
      "s": "ring, R = 3 cm, +40 µC",
      "size": 28,
      "align": "center",
      "color": "#b3402e"
     },
     {
      "k": "q",
      "at": [
       600,
       220
      ],
      "sign": "-",
      "label": "−500 nC",
      "id": "q"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        220
       ],
       [
        200,
        50
       ]
      ],
      "w": 3,
      "color": "#9a94ab",
      "dash": [
       10,
       10
      ]
     },
     {
      "k": "label",
      "at": [
       220,
       130
      ],
      "s": "R",
      "size": 30,
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       400,
       260
      ],
      "s": "z = 4 cm",
      "size": 28,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        50
       ],
       [
        600,
        220
       ]
      ],
      "w": 3,
      "color": "#6b3fc4",
      "dash": [
       12,
       10
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       420,
       110
      ],
      "s": "5 cm",
      "size": 30,
      "align": "center",
      "color": "#6b3fc4",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       170
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       270
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Ring of +charge, a −charge on the axis: find its acceleration",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "diagram": {
    "w": 820,
    "h": 440,
    "parts": [
     {
      "k": "ellipse",
      "at": [
       200,
       220
      ],
      "rx": 46,
      "ry": 170,
      "stroke": "#b3402e",
      "lw": 12
     },
     {
      "k": "arrow",
      "a": [
       40,
       220
      ],
      "b": [
       790,
       220
      ],
      "color": "#9a94ab"
     },
     {
      "k": "label",
      "at": [
       200,
       420
      ],
      "s": "ring, R = 3 cm, +40 µC",
      "size": 28,
      "align": "center",
      "color": "#b3402e"
     },
     {
      "k": "q",
      "at": [
       600,
       220
      ],
      "sign": "-",
      "label": "−500 nC",
      "id": "q"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        220
       ],
       [
        200,
        50
       ]
      ],
      "w": 3,
      "color": "#9a94ab",
      "dash": [
       10,
       10
      ]
     },
     {
      "k": "label",
      "at": [
       220,
       130
      ],
      "s": "R",
      "size": 30,
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       400,
       260
      ],
      "s": "z = 4 cm",
      "size": 28,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        50
       ],
       [
        600,
        220
       ]
      ],
      "w": 3,
      "color": "#6b3fc4",
      "dash": [
       12,
       10
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       420,
       110
      ],
      "s": "5 cm",
      "size": 30,
      "align": "center",
      "color": "#6b3fc4",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       170
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       270
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     }
    ]
   },
   "items": [
    {
     "at": "idea1",
     "text": "Each piece pulls along a slanted line",
     "kind": "bullet"
    },
    {
     "at": "idea2",
     "text": "Top and bottom pieces: sideways pulls CANCEL",
     "kind": "good"
    },
    {
     "at": "idea3",
     "text": "E = kQz / (z² + R²)^(3/2)"
    },
    {
     "at": "idea4",
     "text": "z = 0 → E = 0;  z ≫ R → kQ/z² ✓",
     "kind": "bullet"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "diagram": {
    "w": 820,
    "h": 440,
    "parts": [
     {
      "k": "ellipse",
      "at": [
       200,
       220
      ],
      "rx": 46,
      "ry": 170,
      "stroke": "#b3402e",
      "lw": 12
     },
     {
      "k": "arrow",
      "a": [
       40,
       220
      ],
      "b": [
       790,
       220
      ],
      "color": "#9a94ab"
     },
     {
      "k": "label",
      "at": [
       200,
       420
      ],
      "s": "ring, R = 3 cm, +40 µC",
      "size": 28,
      "align": "center",
      "color": "#b3402e"
     },
     {
      "k": "q",
      "at": [
       600,
       220
      ],
      "sign": "-",
      "label": "−500 nC",
      "id": "q"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        220
       ],
       [
        200,
        50
       ]
      ],
      "w": 3,
      "color": "#9a94ab",
      "dash": [
       10,
       10
      ]
     },
     {
      "k": "label",
      "at": [
       220,
       130
      ],
      "s": "R",
      "size": 30,
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       400,
       260
      ],
      "s": "z = 4 cm",
      "size": 28,
      "align": "center"
     },
     {
      "k": "wire",
      "pts": [
       [
        200,
        50
       ],
       [
        600,
        220
       ]
      ],
      "w": 3,
      "color": "#6b3fc4",
      "dash": [
       12,
       10
      ],
      "show": 1
     },
     {
      "k": "label",
      "at": [
       420,
       110
      ],
      "s": "5 cm",
      "size": 30,
      "align": "center",
      "color": "#6b3fc4",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       170
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     },
     {
      "k": "arrow",
      "a": [
       600,
       220
      ],
      "b": [
       720,
       270
      ],
      "color": "#e0762a",
      "show": 0,
      "w": 4
     }
    ]
   },
   "items": [
    {
     "at": "plan",
     "text": "Plan: ring formula → F = qE → a = F/m",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "√(z² + R²) = √(4² + 3²) = 5 cm"
    },
    {
     "at": "s2",
     "text": "(0.05 m)³ = 1.25 × 10⁻⁴ m³"
    },
    {
     "at": "s3",
     "text": "kQz = 8.99×10⁹ × 40×10⁻⁶ × 0.04 ≈ 14 400"
    },
    {
     "at": "s4",
     "text": "E ≈ 1.15 × 10⁸ N/C (away from ring)"
    },
    {
     "at": "s5",
     "text": "F = qE ≈ −57.5 N (toward ring)",
     "hi": [
      "q"
     ]
    },
    {
     "at": "s6",
     "text": "a = −57.5 ÷ 0.5 ≈ −115 m/s²",
     "kind": "answer"
    }
   ],
   "from": "q"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "+ring, −charge → attraction toward the ring",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "It passes through the center and swings back: it oscillates",
     "kind": "good"
    }
   ],
   "from": "why1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Using kQ/z² up close (only valid when z ≫ R)",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Ignoring the sign: −q feels force opposite to E",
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
     "text": "Ring R = 4 cm, +30 µC; +200 nC, 0.1 kg at z = 3 cm. Acceleration?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "E = k·30µC·0.03 / 0.05³ ≈ 6.5 × 10⁷ N/C"
    },
    {
     "at": "ans2",
     "text": "F ≈ 13 N → a ≈ 130 m/s², away from ring",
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
     "text": "Symmetry cancels sideways pulls · ring formula · F = qE · watch the sign",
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
