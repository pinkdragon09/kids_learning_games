window.LESSON = {
 "title": "Calls Every 3, 4 and 5 Days: How Many Quiet Days?",
 "tag": "AMC 8  ·  2017 PROBLEM 24",
 "cover": true,
 "badge": "STRATEGY: Add, subtract the overlaps, add back the triple",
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
     "word": "call",
     "n": 1,
     "kind": "note",
     "text": "Calls every 3, 4 and 5 days: days with no call?"
    },
    {
     "at": "q2",
     "word": "five",
     "kind": "bullet",
     "text": "Every 3 days, every 4 days, every 5 days"
    },
    {
     "at": "q2",
     "word": "December",
     "kind": "bullet",
     "text": "All three called on Dec 31, 2016"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 78  (B) 80  (C) 144  (D) 146  (E) 152"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Add, subtract the overlaps, add back the triple.",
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
     "text": "✗ Checking all 365 days"
    },
    {
     "at": "strat3",
     "word": "subtract",
     "kind": "good",
     "text": "Quiet days = 365 − call days"
    },
    {
     "at": "strat5",
     "word": "back",
     "kind": "good",
     "text": "Subtract pair days, add back triple days"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Inclusion-exclusion",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s2",
     "word": "seventy",
     "text": "Singles: 121 + 91 + 73 = 285"
    },
    {
     "at": "s3",
     "word": "eighteen",
     "text": "Pairs: 30 + 24 + 18 = 72"
    },
    {
     "at": "s4",
     "word": "six",
     "text": "All three: 6"
    },
    {
     "at": "s5",
     "word": "nineteen",
     "text": "Call days: 285 − 72 + 6 = 219"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 365 − 219 = 146"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "One 60-day block",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "thirty",
     "text": "20 + 15 + 12 − 12 + 1 = 36 call days"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "6 × 24 + 2 = 146  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "triple",
     "kind": "warn",
     "text": "✗ Forgot to add back the triples: 152, (E)"
    },
    {
     "at": "m2",
     "word": "twice",
     "kind": "warn",
     "text": "✗ Just adding counts days twice"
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
     "text": "30 days: calls every 2 days and every 3 days"
    },
    {
     "at": "try2",
     "word": "nobody",
     "kind": "bullet",
     "text": "Days with no call?"
    },
    {
     "at": "ans1",
     "word": "twenty",
     "text": "15 + 10 − 5 = 20 call days"
    },
    {
     "at": "ans2",
     "word": "ten",
     "kind": "answer",
     "text": "30 − 20 = 10 quiet days"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "subtract",
     "kind": "good",
     "text": "Count call days, subtract from the total."
    },
    {
     "at": "recap",
     "word": "triple",
     "kind": "note",
     "text": "Add, subtract overlaps, add back the triple."
    },
    {
     "at": "recap2",
     "word": "inclusion",
     "kind": "note",
     "text": "It's called inclusion-exclusion."
    }
   ]
  }
 ]
};
