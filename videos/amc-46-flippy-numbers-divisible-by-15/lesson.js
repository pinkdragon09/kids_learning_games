window.LESSON = {
 "title": "Flippy Numbers Divisible by 15",
 "tag": "AMC 8  ·  2020 PROBLEM 19",
 "cover": true,
 "badge": "STRATEGY: Split 15 into 3 × 5, one rule at a time",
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
     "word": "fifteen",
     "kind": "note",
     "text": "Five-digit flippy numbers divisible by 15?"
    },
    {
     "at": "q1",
     "word": "alternate",
     "kind": "bullet",
     "text": "Flippy: digits alternate between two digits"
    },
    {
     "at": "q2",
     "word": "not",
     "kind": "bullet",
     "text": "2020 is flippy;  3883 is not"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 3  (B) 4  (C) 5  (D) 6  (E) 8"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Split 15 into 3 × 5, one rule at a time.",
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
     "text": "✗ Testing every flippy number"
    },
    {
     "at": "strat3",
     "word": "three",
     "n": 1,
     "kind": "good",
     "text": "15 = 3 × 5: rule for 5, then rule for 3"
    },
    {
     "at": "strat5",
     "word": "zero",
     "kind": "good",
     "text": "ababa: first digit = last digit ≠ 0"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Rule for 5, then rule for 3",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "five",
     "n": 2,
     "text": "Last digit 0 or 5, can't be 0 → 5"
    },
    {
     "at": "s2",
     "word": "looks",
     "text": "5b5b5"
    },
    {
     "at": "s3",
     "word": "sum",
     "n": 1,
     "text": "Digit sum 15 + 2b"
    },
    {
     "at": "s4",
     "word": "nine",
     "text": "b = 0, 3, 6 or 9"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(B) 4 numbers"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "List them",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "nine",
     "text": "50505, 53535, 56565, 59595"
    },
    {
     "at": "chk2",
     "word": "thirty",
     "text": "Digit sums 15, 21, 27, 33"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "All divisible by 3 and 5  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "zero",
     "n": 1,
     "kind": "warn",
     "text": "✗ Last digit 0 means first digit 0"
    },
    {
     "at": "m2",
     "word": "zero",
     "kind": "warn",
     "text": "✗ Forgetting b = 0: 50505 works"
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
     "word": "fifteen",
     "kind": "bullet",
     "text": "Three-digit flippy numbers divisible by 15?"
    },
    {
     "at": "try2",
     "word": "rules",
     "kind": "bullet",
     "text": "Same two rules"
    },
    {
     "at": "ans1",
     "word": "eight",
     "text": "5b5: 10 + b divisible by 3 → b = 2, 5, 8"
    },
    {
     "at": "ans2",
     "word": "two",
     "n": 1,
     "kind": "answer",
     "text": "525 and 585: 2 numbers"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "time",
     "kind": "good",
     "text": "Big divisor? Split it into simple rules."
    },
    {
     "at": "recap2",
     "word": "match",
     "kind": "note",
     "text": "Use the shape: first and last digits match."
    }
   ]
  }
 ]
};
