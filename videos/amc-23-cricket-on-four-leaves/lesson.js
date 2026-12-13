window.LESSON = {
 "title": "A Cricket on 4 Leaves: Home After 4 Hops?",
 "tag": "AMC 8  ·  2022 PROBLEM 25",
 "cover": true,
 "badge": "STRATEGY: Track only home or away",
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
     "word": "started",
     "kind": "note",
     "text": "4 leaves, 4 hops: back home?"
    },
    {
     "at": "q1",
     "word": "leaves",
     "kind": "bullet",
     "text": "A cricket hops between 4 leaves"
    },
    {
     "at": "q2",
     "word": "equally",
     "kind": "bullet",
     "text": "Each hop: one of the other 3 leaves, equally likely"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 2/9  (B) 19/80  (C) 20/81  (D) 1/4  (E) 7/27"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Track only: home or away?",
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
     "text": "✗ 81 paths to list"
    },
    {
     "at": "strat4",
     "word": "away",
     "kind": "good",
     "text": "Only two states: home or away"
    },
    {
     "at": "strat5",
     "word": "three",
     "kind": "good",
     "text": "Home → away always;  away → home 1/3"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Chance of being home, hop by hop",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "zero",
     "text": "Start: 1,  hop 1: 0"
    },
    {
     "at": "s2",
     "word": "third",
     "text": "Hop 2: 1 × 1/3 = 1/3"
    },
    {
     "at": "s3",
     "word": "ninths",
     "text": "Hop 3: 2/3 × 1/3 = 2/9"
    },
    {
     "at": "s4",
     "word": "twenty",
     "text": "Hop 4: 7/9 × 1/3 = 7/27"
    },
    {
     "at": "s4",
     "word": "Answer",
     "kind": "answer",
     "text": "(E) 7/27"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Count the paths",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "eighty",
     "text": "3⁴ = 81 paths"
    },
    {
     "at": "chk3",
     "word": "twenty",
     "text": "Hop 3: 6 home, 21 away"
    },
    {
     "at": "chk4",
     "word": "Same",
     "kind": "good",
     "text": "21/81 = 7/27  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "leaves",
     "kind": "warn",
     "text": "✗ 4 leaves → 1/4, answer (D)"
    },
    {
     "at": "m2",
     "word": "zero",
     "kind": "warn",
     "text": "✗ 1/3 at every hop: after hop 1 it's 0"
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
     "text": "3 leaves, hop to one of the other 2"
    },
    {
     "at": "try2",
     "word": "four",
     "kind": "bullet",
     "text": "After 4 hops: back home?"
    },
    {
     "at": "ans1",
     "word": "fourth",
     "text": "Chances: 1, 0, 1/2, 1/4, …"
    },
    {
     "at": "ans2",
     "word": "eighths",
     "kind": "answer",
     "text": "3/4 × 1/2 = 3/8"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "track",
     "kind": "good",
     "text": "Only one thing matters? Track just that."
    },
    {
     "at": "recap",
     "word": "away",
     "kind": "note",
     "text": "Home or away is all you need."
    }
   ]
  }
 ]
};
