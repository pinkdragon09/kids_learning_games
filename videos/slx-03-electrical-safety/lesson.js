window.LESSON = {
 "title": "Electrical Safety, Step by Step",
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
     "text": "9 V tingles · a wall outlet can kill · a static spark is harmless?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "Why current, not voltage? How much current from an outlet?",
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
     "text": "Danger levels for current → Ohm's law with body resistance",
     "kind": "good"
    }
   ],
   "from": "strat1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Current does the harm",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       130,
       316.0
      ],
      "w": 360,
      "h": 184.0,
      "text": "barely felt",
      "fill": "#bfe5c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       224.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "you feel it · it hurts",
      "fill": "#fdf0b8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       132.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "muscles lock: can't let go",
      "fill": "#fbd7a8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       40.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "heart can stop",
      "fill": "#f6d3cc",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       118,
       326.0
      ],
      "s": "1 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       234.0
      ],
      "s": "10 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       142.0
      ],
      "s": "100 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "≈ 1 mA: you feel it · ≈ 10 mA: can't let go",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "≈ 100 mA through the chest: heart can stop (fibrillation)",
     "kind": "warn"
    }
   ],
   "from": "k1"
  },
  {
   "section": "KEY CONCEPTS",
   "head": "Your body's resistance",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "rect",
      "at": [
       20,
       60
      ],
      "w": 390,
      "h": 200,
      "text": "dry skin ≈ 100,000 Ω",
      "fill": "#bfe5c9",
      "size": 32,
      "tc": "#1a7f4b"
     },
     {
      "k": "rect",
      "at": [
       450,
       60
      ],
      "w": 390,
      "h": 200,
      "text": "wet skin ≈ 1,000 Ω",
      "fill": "#f6d3cc",
      "size": 32,
      "tc": "#b3402e"
     }
    ]
   },
   "items": [
    {
     "at": "k3",
     "text": "Dry ≈ 100,000 Ω · wet ≈ 1,000 Ω",
     "kind": "bullet"
    }
   ],
   "from": "k3"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "I = V ÷ R",
   "diagram": {
    "w": 860,
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       130,
       316.0
      ],
      "w": 360,
      "h": 184.0,
      "text": "barely felt",
      "fill": "#bfe5c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       224.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "you feel it · it hurts",
      "fill": "#fdf0b8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       132.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "muscles lock: can't let go",
      "fill": "#fbd7a8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       40.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "heart can stop",
      "fill": "#f6d3cc",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "label",
      "at": [
       118,
       326.0
      ],
      "s": "1 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       234.0
      ],
      "s": "10 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       142.0
      ],
      "s": "100 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "arrow",
      "a": [
       620,
       308.7153253636185
      ],
      "b": [
       502,
       308.7153253636185
      ],
      "color": "#6b3fc4",
      "label": null,
      "show": 1,
      "head": 18
     },
     {
      "k": "label",
      "at": [
       630,
       318.7153253636185
      ],
      "s": "dry: 1.2 mA",
      "size": 28,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       620,
       124.71532536361849
      ],
      "b": [
       502,
       124.71532536361849
      ],
      "color": "#b3402e",
      "label": null,
      "show": 2,
      "head": 18
     },
     {
      "k": "label",
      "at": [
       630,
       134.7153253636185
      ],
      "s": "wet: 120 mA",
      "size": 28,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       620,
       412.20968913158214
      ],
      "b": [
       502,
       412.20968913158214
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 3,
      "head": 18
     },
     {
      "k": "label",
      "at": [
       630,
       422.20968913158214
      ],
      "s": "9 V: 0.09 mA",
      "size": 28,
      "color": "#1a7f4b",
      "align": "left",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "I = V ÷ R",
     "kind": "eq"
    },
    {
     "at": "s2",
     "text": "120 ÷ 100,000 = 0.0012 A = 1.2 mA",
     "kind": "eq"
    },
    {
     "at": "s3",
     "text": "120 ÷ 1,000 = 0.12 A = 120 mA!",
     "kind": "warn"
    },
    {
     "at": "s4",
     "text": "9 ÷ 100,000 ≈ 0.09 mA",
     "kind": "eq"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT WORKS",
   "diagram": {
    "w": 860,
    "h": 420,
    "parts": [
     {
      "k": "table",
      "at": [
       10,
       20
      ],
      "cw": 280,
      "ch": 90,
      "head": true,
      "size": 30,
      "rows": [
       [
        "",
        "static spark",
        "wall outlet"
       ],
       [
        "voltage",
        "≈ 10,000 V",
        "120 V"
       ],
       [
        "lasts",
        "≈ 1 µs",
        "while you touch"
       ],
       [
        "harm",
        "tiny",
        "can kill"
       ]
      ]
     }
    ]
   },
   "items": [
    {
     "at": "why",
     "text": "Static: huge voltage, tiny charge, ≈ a millionth of a second",
     "kind": "good"
    },
    {
     "at": "why2",
     "text": "AC (60 Hz): muscle lock, heart rhythm · DC: one jolt",
     "kind": "bullet"
    }
   ],
   "from": "why"
  },
  {
   "section": "WHY IT MATTERS",
   "diagram": {
    "w": 860,
    "h": 520,
    "parts": [
     {
      "k": "rect",
      "at": [
       10,
       20
      ],
      "w": 410,
      "h": 220,
      "text": null,
      "fill": "#bfe5c9",
      "size": 30,
      "tc": null,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       215.0,
       124.0
      ],
      "s": "GFCI outlet",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       215.0,
       160.0
      ],
      "s": "trips at ≈ 5 mA",
      "size": 28,
      "color": "#1a7f4b",
      "align": "center",
      "show": 0
     },
     {
      "k": "rect",
      "at": [
       440,
       20
      ],
      "w": 410,
      "h": 220,
      "text": null,
      "fill": "#d4e1fa",
      "size": 30,
      "tc": null,
      "show": 1
     },
     {
      "k": "label",
      "at": [
       645.0,
       124.0
      ],
      "s": "defibrillator",
      "size": 28,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       645.0,
       160.0
      ],
      "s": "car = Faraday cage",
      "size": 28,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       10,
       270
      ],
      "w": 410,
      "h": 220,
      "text": null,
      "fill": "#f6d3cc",
      "size": 30,
      "tc": null,
      "show": 2
     },
     {
      "k": "label",
      "at": [
       215.0,
       374.0
      ],
      "s": "arc flash",
      "size": 28,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       215.0,
       410.0
      ],
      "s": "current jumps through air",
      "size": 28,
      "color": "#b3402e",
      "align": "center",
      "show": 2
     },
     {
      "k": "rect",
      "at": [
       440,
       270
      ],
      "w": 410,
      "h": 220,
      "text": null,
      "fill": "#fdf0b8",
      "size": 30,
      "tc": null,
      "show": 3
     },
     {
      "k": "label",
      "at": [
       645.0,
       374.0
      ],
      "s": "static sparks",
      "size": 28,
      "color": "#2a2440",
      "align": "center",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       645.0,
       410.0
      ],
      "s": "gas fumes · computer chips",
      "size": 28,
      "color": "#2a2440",
      "align": "center",
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "safe1",
     "text": "GFCI: out ≠ back by ≈ 5 mA → power off",
     "kind": "good"
    },
    {
     "at": "safe2",
     "text": "Defibrillator resets the heart · car body carries lightning around you"
    },
    {
     "at": "safe3",
     "text": "Arc flash: burns without touching",
     "kind": "warn"
    },
    {
     "at": "safe4",
     "text": "Static: sparks at gas pumps, damaged chips → grounding straps"
    }
   ],
   "from": "safe1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ High voltage alone is deadly   ✓ current (and time) does the harm",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Low voltage is always safe   ✓ wet skin → low R → more current",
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
    "h": 540,
    "parts": [
     {
      "k": "rect",
      "at": [
       130,
       316.0
      ],
      "w": 360,
      "h": 184.0,
      "text": "barely felt",
      "fill": "#bfe5c9",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       224.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "you feel it · it hurts",
      "fill": "#fdf0b8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       132.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "muscles lock: can't let go",
      "fill": "#fbd7a8",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "rect",
      "at": [
       130,
       40.0
      ],
      "w": 360,
      "h": 92.0,
      "text": "heart can stop",
      "fill": "#f6d3cc",
      "size": 26,
      "tc": "#2a2440",
      "stroke": false
     },
     {
      "k": "label",
      "at": [
       118,
       326.0
      ],
      "s": "1 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       234.0
      ],
      "s": "10 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "label",
      "at": [
       118,
       142.0
      ],
      "s": "100 mA",
      "size": 28,
      "color": "#2a2440",
      "align": "right"
     },
     {
      "k": "arrow",
      "a": [
       620,
       216.7153253636185
      ],
      "b": [
       502,
       216.7153253636185
      ],
      "color": "#b3402e",
      "label": null,
      "show": 1,
      "head": 18
     },
     {
      "k": "label",
      "at": [
       630,
       226.7153253636185
      ],
      "s": "12 mA",
      "size": 28,
      "color": "#b3402e",
      "align": "left",
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       620,
       251.69475960108628
      ],
      "b": [
       502,
       251.69475960108628
      ],
      "color": "#1a7f4b",
      "label": null,
      "show": 2,
      "head": 18
     },
     {
      "k": "label",
      "at": [
       630,
       261.6947596010863
      ],
      "s": "GFCI: 5 mA",
      "size": 28,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "120 V · sweaty hands ≈ 10,000 Ω → current? how dangerous?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "120 ÷ 10,000 = 0.012 A = 12 mA",
     "kind": "eq"
    },
    {
     "at": "ans2",
     "text": "Past can't let go · a GFCI trips at ≈ 5 mA",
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
     "text": "Current does the harm · 10 mA locks muscles · 100 mA can stop the heart · wet skin → more current",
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
