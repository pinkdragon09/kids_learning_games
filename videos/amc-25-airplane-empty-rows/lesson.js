window.LESSON = {
 "title": "Can the Couple Sit Together? 8 Passengers, 12 Seats",
 "tag": "AMC 8  ·  2024 PROBLEM 25",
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
     "text": "8 passengers, 12 seats: can a couple sit together?"
    },
    {
     "at": "q1",
     "word": "three",
     "kind": "bullet",
     "text": "4 rows of 3 seats"
    },
    {
     "at": "q2",
     "word": "randomly",
     "kind": "bullet",
     "text": "8 passengers sit randomly; a couple is next"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 8/15  (B) 32/55  (C) 20/33  (D) 34/55  (E) 8/11"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Count the opposite.",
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
     "text": "✗ Good seatings are tangled"
    },
    {
     "at": "strat4",
     "word": "neighbors",
     "kind": "good",
     "text": "Bad: no row has two empty neighbors"
    },
    {
     "at": "strat5",
     "word": "window",
     "kind": "good",
     "text": "Each row: full, 1 empty, or both windows empty"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Total minus bad",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "ninety",
     "text": "Empty seats: 12·11·10·9 ÷ 24 = 495"
    },
    {
     "at": "s2",
     "word": "eighty",
     "text": "Bad, one empty per row: 3⁴ = 81"
    },
    {
     "at": "s3",
     "word": "hundred",
     "text": "Windows, full, two singles: 12 × 9 = 108"
    },
    {
     "at": "s4",
     "word": "ninety",
     "text": "Two window rows: 6 → bad = 195"
    },
    {
     "at": "s5",
     "word": "hundred",
     "text": "Good = 495 − 195 = 300"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 300/495 = 20/33"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Count the good ones directly",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "twenty",
     "text": "One row with empty neighbors: 81 each → 324"
    },
    {
     "at": "chk3",
     "word": "Same",
     "kind": "good",
     "text": "324 − 24 counted twice = 300  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "neighbors",
     "kind": "warn",
     "text": "✗ The two window seats aren't neighbors"
    },
    {
     "at": "m2",
     "word": "rows",
     "kind": "warn",
     "text": "✗ Checking only one row"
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
     "word": "three",
     "kind": "bullet",
     "text": "3 rows of 3 seats, 6 passengers"
    },
    {
     "at": "try2",
     "word": "side",
     "kind": "bullet",
     "text": "Chance a couple can sit side by side?"
    },
    {
     "at": "ans1",
     "word": "Forty",
     "text": "84 ways, 45 with no empty neighbors"
    },
    {
     "at": "ans2",
     "word": "thirteen",
     "kind": "answer",
     "text": "39/84 = 13/28"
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
     "text": "Good cases tangled? Count the opposite."
    },
    {
     "at": "recap",
     "word": "subtract",
     "kind": "note",
     "text": "Then subtract from the total."
    }
   ]
  }
 ]
};
