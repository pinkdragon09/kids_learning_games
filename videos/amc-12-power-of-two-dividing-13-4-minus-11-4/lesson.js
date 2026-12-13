window.LESSON = {
 "title": "The Largest Power of 2 Dividing 13⁴ − 11⁴",
 "tag": "AMC 8  ·  2016 PROBLEM 15",
 "cover": true,
 "badge": "STRATEGY: Factor before you compute",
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
     "word": "power",
     "kind": "note",
     "text": "13⁴ − 11⁴: how many factors of 2?"
    },
    {
     "at": "q2",
     "word": "largest",
     "kind": "bullet",
     "text": "The largest power of 2 that divides 13⁴ − 11⁴"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 8  (B) 16  (C) 32  (D) 64  (E) 128"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't compute it. Factor first.",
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
     "text": "✗ Slow way: compute 13⁴ − 11⁴, then keep halving"
    },
    {
     "at": "strat4",
     "word": "squares",
     "kind": "good",
     "text": "a² − b² = (a − b)(a + b)"
    },
    {
     "at": "strat5",
     "word": "twos",
     "kind": "good",
     "text": "Count the 2s in each small factor"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Factor twice, then count 2s",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s2",
     "word": "times",
     "text": "(13² − 11²)(13² + 11²)"
    },
    {
     "at": "s3",
     "word": "twenty",
     "text": "13² − 11² = 2 × 24"
    },
    {
     "at": "s4",
     "word": "ninety",
     "text": "13² + 11² = 169 + 121 = 290"
    },
    {
     "at": "s5",
     "word": "ninety",
     "kind": "good",
     "text": "2s: 1 + 3 + 1"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 2⁵ = 32"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Compute it directly",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "difference",
     "text": "13⁴ − 11⁴ = 13,920"
    },
    {
     "at": "chk3",
     "word": "odd",
     "text": "13,920 = 32 × 435, and 435 is odd"
    },
    {
     "at": "chk4",
     "word": "Same",
     "kind": "good",
     "text": "Exactly five 2s  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "sixteen",
     "kind": "warn",
     "text": "✗ Forgot 290 is even → 16, answer (B)"
    },
    {
     "at": "m2",
     "word": "eight",
     "kind": "warn",
     "text": "✗ 24 = 8 × 3 has three 2s, not two"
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
     "word": "largest",
     "kind": "bullet",
     "text": "The largest power of 2 dividing 9⁴ − 7⁴"
    },
    {
     "at": "try2",
     "word": "factor",
     "kind": "bullet",
     "text": "Factor first, then count the 2s"
    },
    {
     "at": "ans1",
     "word": "plus",
     "n": 1,
     "text": "2 × 16 × 130: 1 + 4 + 1 twos"
    },
    {
     "at": "ans2",
     "word": "sixty",
     "kind": "answer",
     "text": "2⁶ = 64"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "factor",
     "kind": "good",
     "text": "Before computing something huge, try to factor it."
    },
    {
     "at": "recap",
     "word": "read",
     "kind": "note",
     "text": "Small factors are easy to read."
    }
   ]
  }
 ]
};
