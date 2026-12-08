window.LESSON = {
 "title": "Make a Wire Float in Earth's Magnetic Field",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 6  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "rect",
      "at": [
       100,
       268
      ],
      "w": 660,
      "h": 24,
      "fill": "#c9822b",
      "size": 30,
      "stroke": false,
      "id": "wire"
     },
     {
      "k": "label",
      "at": [
       70,
       280
      ],
      "s": "W",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       800,
       280
      ],
      "s": "E",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       180,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       180,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       430,
       520
      ],
      "s": "B = 5 × 10⁻⁵ T, pointing north (into the screen)",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Float a wire using only Earth's magnetic field?",
     "kind": "bullet"
    },
    {
     "at": "q",
     "text": "50 g, 2.0 m, east–west · B = 5 × 10⁻⁵ T north · current?",
     "kind": "note"
    }
   ],
   "from": "hook"
  },
  {
   "section": "STRATEGY",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "rect",
      "at": [
       100,
       268
      ],
      "w": 660,
      "h": 24,
      "fill": "#c9822b",
      "size": 30,
      "stroke": false,
      "id": "wire"
     },
     {
      "k": "label",
      "at": [
       70,
       280
      ],
      "s": "W",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       800,
       280
      ],
      "s": "E",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       180,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       180,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       430,
       520
      ],
      "s": "B = 5 × 10⁻⁵ T, pointing north (into the screen)",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "arrow",
      "a": [
       430,
       255
      ],
      "b": [
       430,
       70
      ],
      "color": "#1a7f4b",
      "label": "F = I L B",
      "lx": 110,
      "ly": 0,
      "w": 8,
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       430,
       305
      ],
      "b": [
       430,
       470
      ],
      "color": "#b3402e",
      "label": "mg = 0.49 N",
      "lx": 110,
      "ly": 0,
      "w": 8,
      "show": 0
     }
    ]
   },
   "items": [
    {
     "at": "strat1",
     "text": "Draw the forces: magnetic force UP = weight DOWN",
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
     "text": "Weight = m g (m in kg, g = 9.8 m/s²)",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Force on a current: F = I L B (wire ⟂ field)",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Right-hand rule: fingers → I, curl → B, thumb → F",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Balance the forces",
   "diagram": {
    "w": 860,
    "h": 560,
    "parts": [
     {
      "k": "rect",
      "at": [
       100,
       268
      ],
      "w": 660,
      "h": 24,
      "fill": "#c9822b",
      "size": 30,
      "stroke": false,
      "id": "wire"
     },
     {
      "k": "label",
      "at": [
       70,
       280
      ],
      "s": "W",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       800,
       280
      ],
      "s": "E",
      "size": 34,
      "align": "center",
      "color": "#5f5a70"
     },
     {
      "k": "label",
      "at": [
       180,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       180,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       330,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       530,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       110
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       680,
       450
      ],
      "s": "⊗",
      "size": 44,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "label",
      "at": [
       430,
       520
      ],
      "s": "B = 5 × 10⁻⁵ T, pointing north (into the screen)",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8"
     },
     {
      "k": "arrow",
      "a": [
       430,
       305
      ],
      "b": [
       430,
       470
      ],
      "color": "#b3402e",
      "label": "mg = 0.49 N",
      "lx": 110,
      "ly": 0,
      "w": 8,
      "show": 0
     },
     {
      "k": "arrow",
      "a": [
       430,
       255
      ],
      "b": [
       430,
       70
      ],
      "color": "#1a7f4b",
      "label": "F = I L B",
      "lx": 110,
      "ly": 0,
      "w": 8,
      "show": 1
     },
     {
      "k": "arrow",
      "a": [
       200,
       235
      ],
      "b": [
       640,
       235
      ],
      "color": "#e0762a",
      "label": "I",
      "ly": -28,
      "w": 6,
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "mg = 0.05 kg × 9.8 = 0.49 N",
     "hi": [
      "wire"
     ]
    },
    {
     "at": "s2",
     "text": "I L B = mg = 0.49 N"
    },
    {
     "at": "s3",
     "text": "L B = 2.0 × 5 × 10⁻⁵ = 1 × 10⁻⁴"
    },
    {
     "at": "s4",
     "text": "I = 0.49 ÷ 10⁻⁴ = 4900 A",
     "kind": "answer"
    },
    {
     "at": "s5",
     "text": "East × north = up → current flows EAST"
    }
   ],
   "from": "s1"
  },
  {
   "section": "WHY IT MATTERS",
   "items": [
    {
     "at": "why1",
     "text": "Earth's field ≈ 1/100 of a fridge magnet → enormous current",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "A real wire would melt long before it floated",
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
     "text": "✗ m = 50   ✓ m = 0.05 kg",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Wire along the field   ✓ It must cross the field",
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
     "text": "20 g wire, 0.5 m long, B = 0.2 T. Current to float?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "mg = 0.196 N · L B = 0.1"
    },
    {
     "at": "ans2",
     "text": "I = 0.196 ÷ 0.1 ≈ 2 A",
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
     "text": "I L B = m g · grams → kg · right-hand rule for direction",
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
