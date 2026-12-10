window.LESSON = {
 "title": "Multiples of 3 or 5: Don't Count Twice",
 "tag": "MATHCOUNTS-STYLE SPRINT  ·  PROBLEM 19",
 "cover": true,
 "badge": "TOOL: Inclusion-exclusion",
 "cta": {
  "top": "Watch the one-minute Short · practice free",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 19",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "What is the sum of all positive integers less than",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "100 that are multiples of 3 or 5?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       290
      ],
      "s": "3 + 5 + 6 + 9 + 10 + 12 + 15 + …",
      "size": 38,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       380
      ],
      "s": "… + 99",
      "size": 38,
      "color": "#2a2440",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       450,
       540
      ],
      "s": "total = ?",
      "size": 64,
      "color": "#b3402e",
      "align": "center"
     }
    ]
   },
   "items": [
    {
     "at": "hook",
     "text": "Sum of multiples of 3 or 5 below 100?",
     "kind": "bullet"
    },
    {
     "at": "hook_2",
     "text": "Cleaner than adding one by one",
     "kind": "note"
    },
    {
     "at": "strat",
     "text": "Tool: inclusion-exclusion",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "KEY IDEA",
   "head": "Factor out, then add",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 19",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "What is the sum of all positive integers less than",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "100 that are multiples of 3 or 5?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       40,
       260
      ],
      "s": "1 + 2 + … + n = n(n + 1) ÷ 2",
      "size": 38,
      "color": "#2a2440",
      "align": "left",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       40,
       350
      ],
      "s": "3 + 6 + … + 99 = 3 × (1 + … + 33)",
      "size": 34,
      "color": "#6b3fc4",
      "align": "left",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       450
      ],
      "s": "15, 30, 45, … are in both lists",
      "size": 34,
      "color": "#b3402e",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "k1",
     "text": "1 + … + n = n(n + 1) ÷ 2",
     "kind": "bullet"
    },
    {
     "at": "k2",
     "text": "Factor out the 3",
     "kind": "bullet"
    },
    {
     "at": "k3",
     "text": "Multiples of 15: counted twice → subtract once",
     "kind": "bullet"
    }
   ],
   "from": "k1"
  },
  {
   "section": "WORKED SOLUTION",
   "head": "Add both, subtract the overlap",
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "SPRINT · PROBLEM 19",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "What is the sum of all positive integers less than",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "100 that are multiples of 3 or 5?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       330,
       440
      ],
      "r": 180,
      "fill": "rgba(74,127,224,.18)",
      "text": null,
      "stroke": "#4a7fe0",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       570,
       440
      ],
      "r": 180,
      "fill": "rgba(224,90,79,.18)",
      "text": null,
      "stroke": "#e05a4f",
      "lw": 4
     },
     {
      "k": "label",
      "at": [
       250,
       235
      ],
      "s": "multiples of 3",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       650,
       235
      ],
      "s": "multiples of 5",
      "size": 26,
      "color": "#e05a4f",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       240,
       440
      ],
      "s": "1683",
      "size": 36,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       660,
       440
      ],
      "s": "950",
      "size": 36,
      "color": "#e05a4f",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       450,
       440
      ],
      "s": "315",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 3
     },
     {
      "k": "label",
      "at": [
       40,
       700
      ],
      "s": "1683 + 950 − 315 = 2318",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 4
     }
    ]
   },
   "items": [
    {
     "at": "s1",
     "text": "Multiples of 3: up to 99 = 3 × 33"
    },
    {
     "at": "s2",
     "text": "3 × 561 = 1683"
    },
    {
     "at": "s3",
     "text": "Multiples of 5: 5 × 190 = 950"
    },
    {
     "at": "s4",
     "text": "Multiples of 15: 15 × 21 = 315"
    },
    {
     "at": "s5",
     "text": "1683 + 950 − 315 = 2318",
     "kind": "good"
    },
    {
     "at": "why",
     "text": "15, 30, … were in both lists",
     "kind": "note"
    }
   ],
   "from": "s1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ Include 100 → less than 100: stop at 99 and 95",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Subtract the overlap twice → once",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 760,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 152,
      "text": null,
      "fill": "#fffdf4",
      "size": 30,
      "tc": null,
      "stroke": "#d8cfb8",
      "r": 14
     },
     {
      "k": "label",
      "at": [
       24,
       30
      ],
      "s": "YOUR TURN",
      "size": 22,
      "color": "#5f5a70",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       70
      ],
      "s": "What is the sum of all integers from 1 to 100",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       114
      ],
      "s": "that are multiples of 4 or 6?",
      "size": 32,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       330,
       440
      ],
      "r": 180,
      "fill": "rgba(74,127,224,.18)",
      "text": null,
      "stroke": "#4a7fe0",
      "lw": 4
     },
     {
      "k": "circle",
      "at": [
       570,
       440
      ],
      "r": 180,
      "fill": "rgba(224,90,79,.18)",
      "text": null,
      "stroke": "#e05a4f",
      "lw": 4
     },
     {
      "k": "label",
      "at": [
       250,
       235
      ],
      "s": "multiples of 4",
      "size": 26,
      "color": "#4a7fe0",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       650,
       235
      ],
      "s": "multiples of 6",
      "size": 26,
      "color": "#e05a4f",
      "align": "center"
     },
     {
      "k": "label",
      "at": [
       240,
       440
      ],
      "s": "1300",
      "size": 36,
      "color": "#4a7fe0",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       660,
       440
      ],
      "s": "816",
      "size": 36,
      "color": "#e05a4f",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       440
      ],
      "s": "432",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       40,
       700
      ],
      "s": "1300 + 816 − 432 = 1684",
      "size": 40,
      "color": "#1a7f4b",
      "align": "left",
      "show": 2
     }
    ]
   },
   "items": [
    {
     "at": "try",
     "text": "Sum of multiples of 4 or 6, from 1 to 100?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "4s: 1300 · 6s: 816 · overlap (12s): 432"
    },
    {
     "at": "ans2",
     "text": "1684",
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
     "text": "Factor out · sum each list · add · subtract the overlap once",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ]
};
