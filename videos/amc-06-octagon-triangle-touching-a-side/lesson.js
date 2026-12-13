window.LESSON = {
 "title": "Octagon Triangles That Touch a Side",
 "tag": "AMC 8  ·  2018 PROBLEM 23",
 "cover": true,
 "badge": "STRATEGY: Count the opposite",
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
     "word": "side",
     "kind": "note",
     "text": "Does the triangle share a side with the octagon?"
    },
    {
     "at": "q1",
     "word": "random",
     "kind": "bullet",
     "text": "3 random vertices of a regular octagon"
    },
    {
     "at": "q2",
     "word": "triangle",
     "kind": "bullet",
     "text": "Joined into a triangle"
    },
    {
     "at": "q3",
     "word": "least",
     "kind": "bullet",
     "text": "P(at least one side is an octagon side)?"
    },
    {
     "at": "q3",
     "word": "octagon",
     "kind": "note",
     "text": "(A) 2/7  (B) 5/42  (C) 11/14  (D) 5/7  (E) 6/7"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't count “at least one”. Count the opposite.",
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
     "text": "✗ Slow way: one side or two sides, without double counting"
    },
    {
     "at": "strat3",
     "word": "opposite",
     "kind": "good",
     "text": "Count triangles with no shared side"
    },
    {
     "at": "strat5",
     "word": "subtract",
     "kind": "good",
     "text": "Want = all − none"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "All minus none",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "fifty",
     "text": "All: (8 × 7 × 6) ÷ 6 = 56"
    },
    {
     "at": "s3",
     "word": "six",
     "n": 0,
     "text": "No shared side: 6 ways per first corner"
    },
    {
     "at": "s4",
     "word": "three",
     "text": "8 × 6 = 48, counted 3 times each"
    },
    {
     "at": "s5",
     "word": "sixteen",
     "text": "48 ÷ 3 = 16 with no shared side"
    },
    {
     "at": "s6",
     "word": "forty",
     "kind": "good",
     "text": "56 − 16 = 40 share a side"
    },
    {
     "at": "s7",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 40/56 = 5/7"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Count it directly",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "eight",
     "text": "Two shared sides (3 in a row): 8"
    },
    {
     "at": "chk3",
     "word": "thirty",
     "text": "Exactly one: 8 sides × 4 third corners = 32"
    },
    {
     "at": "chk4",
     "word": "forty",
     "kind": "good",
     "text": "8 + 32 = 40  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "twice",
     "kind": "warn",
     "text": "✗ 8 sides × 6 corners = 48: counts two-side triangles twice (6/7)"
    },
    {
     "at": "m2",
     "word": "three",
     "kind": "warn",
     "text": "✗ Forgot ÷ 3: 48 “no-side” triangles out of 56?"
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
     "word": "hexagon",
     "kind": "bullet",
     "text": "3 random corners of a regular hexagon"
    },
    {
     "at": "try2",
     "word": "probability",
     "kind": "bullet",
     "text": "P(at least one side is a hexagon side)?"
    },
    {
     "at": "ans1",
     "word": "two",
     "n": 0,
     "text": "20 triangles, only 2 share no side"
    },
    {
     "at": "ans2",
     "word": "tenths",
     "kind": "answer",
     "text": "18/20 = 9/10"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "opposite",
     "kind": "good",
     "text": "“At least one”? Count the opposite."
    },
    {
     "at": "recap",
     "word": "total",
     "kind": "note",
     "text": "Then subtract it from the total."
    }
   ]
  }
 ]
};
