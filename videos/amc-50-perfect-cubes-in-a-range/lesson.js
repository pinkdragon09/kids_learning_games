window.LESSON = {
 "title": "How Many Perfect Cubes Between 2⁸ + 1 and 2¹⁸ + 1?",
 "tag": "AMC 8  ·  2018 PROBLEM 25",
 "cover": true,
 "badge": "STRATEGY: Count the cube roots instead",
 "cta": {
  "top": "More problems on the channel",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "from": "hook",
   "section": "THE CHALLENGE",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "hook",
     "word": "cubes",
     "kind": "note",
     "text": "Perfect cubes from 2⁸ + 1 to 2¹⁸ + 1?"
    },
    {
     "at": "q2",
     "word": "ends",
     "n": 1,
     "kind": "bullet",
     "text": "From 2⁸ + 1 to 2¹⁸ + 1, inclusive"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 4  (B) 9  (C) 10  (D) 57  (E) 58"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Count the cube roots instead.",
   "wide": true,
   "diagram": {
    "w": 1800,
    "h": 440,
    "parts": []
   },
   "items": [
    {
     "at": "strat2",
     "kind": "warn",
     "text": "✗ Listing cubes up to 262,145"
    },
    {
     "at": "strat4",
     "word": "largest",
     "kind": "good",
     "text": "Smallest and largest cube root"
    },
    {
     "at": "strat5",
     "word": "cube",
     "kind": "good",
     "text": "Shortcut: 2¹⁸ = (2⁶)³"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Smallest and largest root",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "small",
     "text": "2⁸ + 1 = 257;  6³ = 216 too small"
    },
    {
     "at": "s2",
     "word": "seven",
     "n": 1,
     "text": "7³ = 343: smallest root 7"
    },
    {
     "at": "s3",
     "word": "sixty",
     "text": "2¹⁸ = (2⁶)³ = 64³"
    },
    {
     "at": "s4",
     "word": "largest",
     "text": "Largest root 64"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(E) 64 − 7 + 1 = 58"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Check the ends",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "inside",
     "text": "7³ = 343: inside"
    },
    {
     "at": "chk2",
     "word": "past",
     "text": "65³ = 274,625: past 262,145"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "Roots 7 to 64: 58  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "ends",
     "kind": "warn",
     "text": "✗ 64 − 7 = 57 forgets an end: (D)"
    },
    {
     "at": "m2",
     "word": "cube",
     "kind": "warn",
     "text": "✗ Missing that 2¹⁸ is a cube"
    }
   ]
  },
  {
   "from": "try",
   "section": "YOUR TURN",
   "pause": true,
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "try",
     "word": "squares",
     "kind": "bullet",
     "text": "Perfect squares from 2⁶ + 1 to 2¹² + 1?"
    },
    {
     "at": "try2",
     "word": "ends",
     "kind": "bullet",
     "text": "Count roots, include both ends"
    },
    {
     "at": "ans1",
     "word": "fits",
     "text": "65 → first square 9² = 81"
    },
    {
     "at": "ans2",
     "word": "fifty",
     "kind": "answer",
     "text": "2¹² = 64²: 64 − 9 + 1 = 56"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "roots",
     "kind": "good",
     "text": "Perfect powers in a range? Count the roots."
    },
    {
     "at": "recap2",
     "word": "one",
     "n": 1,
     "kind": "note",
     "text": "From a to b inclusive: b − a + 1 numbers."
    }
   ]
  }
 ]
};
