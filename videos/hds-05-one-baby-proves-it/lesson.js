window.LESSON = {
 "title": "Testcross: One Baby Proves It",
 "tag": "GENE LAB  ·  HEREDITY",
 "cta": {
  "top": "Practice more Heredity",
  "big": "GENE LAB",
  "sub": "Free interactive heredity tutorial · no sign-up"
 },
 "scenes": [
  {
   "section": "TESTCROSS",
   "diagram": {
    "w": 900,
    "h": 720,
    "parts": [
     {
      "k": "person",
      "at": [
       300,
       100
      ],
      "sex": "m",
      "st": "aff",
      "label": "black",
      "g": null
     },
     {
      "k": "person",
      "at": [
       600,
       100
      ],
      "sex": "f",
      "st": "un",
      "label": "white",
      "g": null
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        100
       ],
       [
        560,
        100
       ]
      ],
      "grow": true
     },
     {
      "k": "beads",
      "at": [
       300,
       100
      ],
      "g": "B?"
     },
     {
      "k": "beads",
      "at": [
       600,
       100
      ],
      "g": "bb"
     },
     {
      "k": "rect",
      "at": [
       40,
       230
      ],
      "w": 390,
      "h": 70,
      "text": "if BB: all black",
      "fill": "#ece4fb",
      "size": 32,
      "tc": "#6b3fc4",
      "show": 1
     },
     {
      "k": "rect",
      "at": [
       470,
       230
      ],
      "w": 390,
      "h": 70,
      "text": "if Bb: half white",
      "fill": "#ece4fb",
      "size": 32,
      "tc": "#6b3fc4",
      "show": 2
     },
     {
      "k": "wire",
      "pts": [
       [
        340,
        100
       ],
       [
        560,
        100
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        450.0,
        100
       ],
       [
        450.0,
        360
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        270,
        360
       ],
       [
        630,
        360
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        270,
        360
       ],
       [
        270,
        400
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        390,
        360
       ],
       [
        390,
        400
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        510,
        360
       ],
       [
        510,
        400
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "wire",
      "pts": [
       [
        630,
        360
       ],
       [
        630,
        400
       ]
      ],
      "grow": true,
      "show": 4
     },
     {
      "k": "person",
      "at": [
       270,
       440
      ],
      "sex": "f",
      "st": "aff",
      "label": null,
      "g": null,
      "show": 4
     },
     {
      "k": "person",
      "at": [
       390,
       440
      ],
      "sex": "m",
      "st": "aff",
      "label": null,
      "g": null,
      "show": 4
     },
     {
      "k": "person",
      "at": [
       510,
       440
      ],
      "sex": "f",
      "st": "un",
      "label": null,
      "g": null,
      "show": 4
     },
     {
      "k": "person",
      "at": [
       630,
       440
      ],
      "sex": "m",
      "st": "aff",
      "label": null,
      "g": null,
      "show": 4
     },
     {
      "k": "label",
      "at": [
       510,
       520
      ],
      "s": "white!",
      "size": 34,
      "color": "#e0762a",
      "align": "center",
      "show": 4
     },
     {
      "k": "beads",
      "at": [
       510,
       440
      ],
      "g": "bb",
      "show": 5
     },
     {
      "k": "beads",
      "at": [
       300,
       100
      ],
      "g": "Bb",
      "show": 5,
      "dur": 1.5
     },
     {
      "k": "label",
      "at": [
       450,
       650
      ],
      "s": "black parent = Bb",
      "size": 44,
      "color": "#1a7f4b",
      "align": "center",
      "show": 5
     }
    ]
   },
   "pause": true,
   "items": [
    {
     "at": "hook",
     "text": "Black: BB or Bb?",
     "kind": "bullet"
    },
    {
     "at": "s1",
     "text": "Cross with bb",
     "kind": "bullet"
    },
    {
     "at": "s2",
     "text": "BB → all black",
     "kind": "bullet"
    },
    {
     "at": "s3",
     "text": "Bb → about half white",
     "kind": "bullet"
    },
    {
     "at": "pause",
     "text": "One white baby → ?",
     "kind": "bullet"
    },
    {
     "at": "ans",
     "text": "Bb!",
     "kind": "answer"
    }
   ],
   "from": "hook"
  },
  {
   "section": "CAREFUL",
   "items": [
    {
     "at": "s4",
     "text": "All black → probably BB · small litters can fool you",
     "kind": "warn"
    }
   ],
   "from": "s4"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "One recessive baby → the parent is a carrier",
     "kind": "good"
    }
   ],
   "from": "recap"
  }
 ],
 "portrait": true
};
