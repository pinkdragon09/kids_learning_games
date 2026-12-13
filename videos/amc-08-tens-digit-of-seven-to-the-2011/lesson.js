window.LESSON = {
 "title": "The Tens Digit of 7 to the 2011th Power",
 "tag": "AMC 8  ·  2011 PROBLEM 22",
 "cover": true,
 "badge": "STRATEGY: The last two digits repeat",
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
     "word": "tens",
     "kind": "note",
     "text": "A 1700-digit number: what is its tens digit?"
    },
    {
     "at": "q1",
     "word": "tens",
     "kind": "bullet",
     "text": "The tens digit of 7²⁰¹¹"
    },
    {
     "at": "q2",
     "word": "choices",
     "kind": "note",
     "text": "(A) 0  (B) 1  (C) 3  (D) 4  (E) 7"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't compute it. Keep the last two digits.",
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
     "text": "✗ Slow way: multiply by 7 two thousand times"
    },
    {
     "at": "strat3",
     "word": "repeat",
     "kind": "good",
     "text": "Only the last two digits matter"
    },
    {
     "at": "strat5",
     "word": "cycle",
     "kind": "good",
     "text": "07 → 49 → 43 → 01 → 07 …  a cycle of 4"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Find the cycle, then the spot",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "forty",
     "text": "7¹ → 07,  7² → 49"
    },
    {
     "at": "s2",
     "word": "one",
     "text": "7³ = 343 → 43,  7⁴ → 01"
    },
    {
     "at": "s3",
     "word": "four",
     "text": "Then 07 again: cycle length 4"
    },
    {
     "at": "s4",
     "word": "three",
     "text": "2011 = 4 × 502 + 3"
    },
    {
     "at": "s5",
     "word": "forty",
     "kind": "good",
     "text": "Spot 3 in the cycle: 43"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 4"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Test the cycle on 7⁷",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "three",
     "n": 1,
     "text": "7 = 4 × 1 + 3, so the cycle says 43"
    },
    {
     "at": "chk3",
     "word": "hundred",
     "text": "7⁷ = 823,543"
    },
    {
     "at": "chk4",
     "word": "checks",
     "kind": "good",
     "text": "Ends in 43, as predicted  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "units",
     "kind": "warn",
     "text": "✗ Last-digit cycle 7, 9, 3, 1 → finds the units digit 3, answer (C)"
    },
    {
     "at": "m2",
     "word": "spot",
     "kind": "warn",
     "text": "✗ Remainder 3 is spot 3 (43), not spot 4 (01)"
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
     "word": "tens",
     "kind": "bullet",
     "text": "The tens digit of 43²⁰²⁷"
    },
    {
     "at": "try2",
     "word": "cycle",
     "kind": "bullet",
     "text": "Find the last-two-digit cycle first"
    },
    {
     "at": "ans1",
     "word": "cycle",
     "text": "43 → 49 → 07 → 01 → 43 …"
    },
    {
     "at": "ans2",
     "word": "zero",
     "n": 1,
     "kind": "answer",
     "text": "2027 = 4 × 506 + 3 → 07: tens digit 0"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "cycle",
     "kind": "good",
     "text": "Too big to compute? Keep only the digits you need."
    },
    {
     "at": "recap",
     "word": "cycle",
     "kind": "note",
     "text": "Then look for a cycle."
    }
   ]
  }
 ]
};
