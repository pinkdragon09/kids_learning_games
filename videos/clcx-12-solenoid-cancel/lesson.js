window.LESSON = {
 "title": "Cancel a Solenoid's Field With a Tiny Solenoid",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 12  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 12",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "coil",
      "a": [
       80,
       180
      ],
      "b": [
       620,
       180
      ],
      "n": 14,
      "color": "#e0762a"
     },
     {
      "k": "rect",
      "at": [
       70,
       120
      ],
      "w": 560,
      "h": 120,
      "fill": "rgba(236,228,251,.0)",
      "stroke": "#9a94ab"
     },
     {
      "k": "arrow",
      "a": [
       160,
       180
      ],
      "b": [
       560,
       180
      ],
      "color": "#b3402e",
      "w": 6,
      "label": "B = μ₀NI/L",
      "ly": -90,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       290
      ],
      "s": "big solenoid: N turns, length L",
      "size": 26,
      "align": "center"
     },
     {
      "k": "coil",
      "a": [
       640,
       180
      ],
      "b": [
       700,
       180
      ],
      "n": 3,
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       670,
       100
      ],
      "s": "tiny: L/50",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       760,
       180
      ],
      "b": [
       660,
       180
      ],
      "color": "#3b6fd8",
      "w": 6,
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Cancel a big solenoid's field with a tiny one",
     "kind": "bullet"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "coil",
      "a": [
       80,
       180
      ],
      "b": [
       620,
       180
      ],
      "n": 14,
      "color": "#e0762a"
     },
     {
      "k": "rect",
      "at": [
       70,
       120
      ],
      "w": 560,
      "h": 120,
      "fill": "rgba(236,228,251,.0)",
      "stroke": "#9a94ab"
     },
     {
      "k": "arrow",
      "a": [
       160,
       180
      ],
      "b": [
       560,
       180
      ],
      "color": "#b3402e",
      "w": 6,
      "label": "B = μ₀NI/L",
      "ly": -90,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       290
      ],
      "s": "big solenoid: N turns, length L",
      "size": 26,
      "align": "center"
     },
     {
      "k": "coil",
      "a": [
       640,
       180
      ],
      "b": [
       700,
       180
      ],
      "n": 3,
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       670,
       100
      ],
      "s": "tiny: L/50",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       760,
       180
      ],
      "b": [
       660,
       180
      ],
      "color": "#3b6fd8",
      "w": 6,
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "idea1",
     "text": "B = μ₀ (N/L) I: turns per LENGTH matters"
    },
    {
     "at": "idea2",
     "text": "Same turns, shorter coil → much stronger field",
     "kind": "bullet"
    },
    {
     "at": "idea3",
     "text": "At the END of a long solenoid: B = ½ × center",
     "kind": "good"
    },
    {
     "at": "idea4",
     "text": "Two half-solenoids joined = one full → each gives half",
     "kind": "bullet"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "coil",
      "a": [
       80,
       180
      ],
      "b": [
       620,
       180
      ],
      "n": 14,
      "color": "#e0762a"
     },
     {
      "k": "rect",
      "at": [
       70,
       120
      ],
      "w": 560,
      "h": 120,
      "fill": "rgba(236,228,251,.0)",
      "stroke": "#9a94ab"
     },
     {
      "k": "arrow",
      "a": [
       160,
       180
      ],
      "b": [
       560,
       180
      ],
      "color": "#b3402e",
      "w": 6,
      "label": "B = μ₀NI/L",
      "ly": -90,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       290
      ],
      "s": "big solenoid: N turns, length L",
      "size": 26,
      "align": "center"
     },
     {
      "k": "coil",
      "a": [
       640,
       180
      ],
      "b": [
       700,
       180
      ],
      "n": 3,
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       670,
       100
      ],
      "s": "tiny: L/50",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       760,
       180
      ],
      "b": [
       660,
       180
      ],
      "color": "#3b6fd8",
      "w": 6,
      "show": 3
     }
    ]
   },
   "items": [
    {
     "at": "plan",
     "text": "Plan: both fields → set equal → reverse the tiny one",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "B_end = ½ μ₀NI / L"
    },
    {
     "at": "s2",
     "text": "B_tiny = μ₀N·I_s / (L/50) = 50 μ₀N·I_s / L"
    },
    {
     "at": "s3",
     "text": "50 I_s = ½ I"
    },
    {
     "at": "s4",
     "text": "I_s = I / 100, opposite direction",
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
     "text": "Turns packed 50× tighter → 50× the field per amp",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "50× stronger × only half the job → factor 100",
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
     "text": "✗ Using the center field at the end (it's half)",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Same direction: to cancel, reverse the current",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "diagram": {
    "w": 860,
    "h": 360,
    "parts": [
     {
      "k": "coil",
      "a": [
       80,
       180
      ],
      "b": [
       620,
       180
      ],
      "n": 14,
      "color": "#e0762a"
     },
     {
      "k": "rect",
      "at": [
       70,
       120
      ],
      "w": 560,
      "h": 120,
      "fill": "rgba(236,228,251,.0)",
      "stroke": "#9a94ab"
     },
     {
      "k": "arrow",
      "a": [
       160,
       180
      ],
      "b": [
       560,
       180
      ],
      "color": "#b3402e",
      "w": 6,
      "label": "B = μ₀NI/L",
      "ly": -90,
      "show": 0
     },
     {
      "k": "label",
      "at": [
       340,
       290
      ],
      "s": "big solenoid: N turns, length L",
      "size": 26,
      "align": "center"
     },
     {
      "k": "coil",
      "a": [
       640,
       180
      ],
      "b": [
       700,
       180
      ],
      "n": 3,
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       670,
       100
      ],
      "s": "tiny: L/50",
      "size": 26,
      "align": "center",
      "color": "#3b6fd8",
      "show": 2
     },
     {
      "k": "arrow",
      "a": [
       760,
       180
      ],
      "b": [
       660,
       180
      ],
      "color": "#3b6fd8",
      "w": 6,
      "show": 3
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "Tiny coil: 2N turns, length L/40. Current to cancel?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "Turns per length: 2N ÷ (L/40) = 80 N/L → 80× per amp"
    },
    {
     "at": "ans2",
     "text": "80 I_s = ½ I → I_s = I / 160, opposite",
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
     "text": "B ∝ turns per length · end field = ½ · equal and opposite",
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
