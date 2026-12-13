window.LESSON = {
 "title": "Sharing 24 Apples, at Least 2 Each",
 "tag": "AMC 8  ·  2019 PROBLEM 25",
 "cover": true,
 "badge": "STRATEGY: Hand out what's required first",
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
     "word": "shared",
     "kind": "note",
     "text": "24 apples, 3 people, at least 2 each: how many ways?"
    },
    {
     "at": "q1",
     "word": "share",
     "kind": "bullet",
     "text": "Alice shares 24 apples with Becky and Chris"
    },
    {
     "at": "q2",
     "word": "least",
     "kind": "bullet",
     "text": "Each person ends up with at least 2"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 105  (B) 114  (C) 190  (D) 210  (E) 380"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Hand out what's required, then count the rest.",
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
     "text": "✗ Slow way: list every split"
    },
    {
     "at": "strat4",
     "word": "eighteen",
     "kind": "good",
     "text": "Give 2 each: 18 apples left, no rules"
    },
    {
     "at": "strat5",
     "word": "dividers",
     "kind": "good",
     "text": "18 apples + 2 dividers in a row"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Apples and dividers",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "left",
     "text": "24 − 6 = 18 free apples"
    },
    {
     "at": "s2",
     "word": "twenty",
     "text": "18 apples + 2 dividers = 20 spots"
    },
    {
     "at": "s3",
     "word": "Chris",
     "text": "Alice | Becky | Chris"
    },
    {
     "at": "s4",
     "word": "two",
     "n": 1,
     "text": "Choose 2 of 20 spots: 20 × 19 ÷ 2"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 190"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Fix Alice's share",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "nineteen",
     "text": "Alice 2: Becky 2 to 20 → 19 ways"
    },
    {
     "at": "chk2",
     "word": "eighteen",
     "text": "Alice 3: 18 ways, and so on"
    },
    {
     "at": "chk3",
     "word": "one",
     "text": "19 + 18 + 17 + … + 1"
    },
    {
     "at": "chk4",
     "word": "Same",
     "kind": "good",
     "text": "= 19 × 20 ÷ 2 = 190  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "six",
     "kind": "warn",
     "text": "✗ Forgot to hand out the 6 required apples"
    },
    {
     "at": "m2",
     "word": "different",
     "kind": "warn",
     "text": "✗ 2-2-20 and 20-2-2 are different ways"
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
     "word": "cookies",
     "kind": "bullet",
     "text": "10 cookies, 3 kids, at least 1 each"
    },
    {
     "at": "try2",
     "word": "ways",
     "kind": "bullet",
     "text": "How many ways?"
    },
    {
     "at": "ans1",
     "word": "nine",
     "text": "7 cookies + 2 dividers = 9 spots"
    },
    {
     "at": "ans2",
     "word": "thirty",
     "kind": "answer",
     "text": "9 × 8 ÷ 2 = 36 ways"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "first",
     "kind": "good",
     "text": "Hand out what's required first."
    },
    {
     "at": "recap",
     "word": "dividers",
     "kind": "note",
     "text": "Then count the free part with dividers."
    }
   ]
  }
 ]
};
