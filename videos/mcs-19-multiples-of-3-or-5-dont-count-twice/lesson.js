window.LESSON = {
 "title": "Multiples of 3 or 5",
 "tag": "SPRINT  ·  INCLUSION-EXCLUSION",
 "portrait": true,
 "cover": true,
 "cta": {
  "top": "More free practice",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "section": "CAN YOU SOLVE IT?",
   "diagram": {
    "w": 900,
    "h": 952,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 342,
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
       100
      ],
      "s": "What is the sum of all",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       162
      ],
      "s": "positive integers less than",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       224
      ],
      "s": "100 that are multiples of 3",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       286
      ],
      "s": "or 5?",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       450,
       482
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
       572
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
       732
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
     "text": "Multiples of 3 or 5 below 100: sum?",
     "kind": "bullet"
    },
    {
     "at": "plan",
     "text": "Inclusion-exclusion",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "DON'T COUNT TWICE",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 952,
    "parts": [
     {
      "k": "rect",
      "at": [
       0,
       0
      ],
      "w": 900,
      "h": 342,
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
       100
      ],
      "s": "What is the sum of all",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       162
      ],
      "s": "positive integers less than",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       224
      ],
      "s": "100 that are multiples of 3",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "label",
      "at": [
       24,
       286
      ],
      "s": "or 5?",
      "size": 40,
      "color": "#2a2440",
      "align": "left"
     },
     {
      "k": "circle",
      "at": [
       330,
       632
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
       632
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
       427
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
       427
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
       632
      ],
      "s": "1683",
      "size": 36,
      "color": "#4a7fe0",
      "align": "center",
      "show": 0
     },
     {
      "k": "label",
      "at": [
       660,
       632
      ],
      "s": "950",
      "size": 36,
      "color": "#e05a4f",
      "align": "center",
      "show": 1
     },
     {
      "k": "label",
      "at": [
       450,
       632
      ],
      "s": "?",
      "size": 30,
      "color": "#6b3fc4",
      "align": "center",
      "show": 2
     },
     {
      "k": "label",
      "at": [
       40,
       892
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
     "text": "3s: 1683"
    },
    {
     "at": "s2",
     "text": "5s: 950"
    },
    {
     "at": "s3",
     "text": "15s counted twice → subtract"
    },
    {
     "at": "pause",
     "text": "Pause: the total?",
     "kind": "bullet"
    },
    {
     "at": "answer",
     "text": "2318!",
     "kind": "answer"
    }
   ],
   "from": "s1"
  }
 ]
};
