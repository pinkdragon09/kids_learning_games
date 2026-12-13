window.LESSON = {
 "title": "a + b + c = 0: What Can This Sign Sum Be?",
 "tag": "AMC 8  ·  2017 PROBLEM 21",
 "cover": true,
 "badge": "STRATEGY: Split into sign cases",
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
     "word": "values",
     "kind": "note",
     "text": "a + b + c = 0: what can the sign sum be?"
    },
    {
     "at": "q1",
     "word": "zero",
     "kind": "bullet",
     "text": "a, b, c are nonzero, and a + b + c = 0"
    },
    {
     "at": "q2",
     "word": "Add",
     "kind": "bullet",
     "text": "Find a/|a| + b/|b| + c/|c| + abc/|abc|"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 0  (B) 1 and −1  (C) 2 and −2  (D) 0, 2, −2  (E) 0, 1, −1"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Endless numbers, but only a few sign patterns.",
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
     "text": "✗ Slow way: try lots of numbers"
    },
    {
     "at": "strat4",
     "word": "sign",
     "kind": "good",
     "text": "a/|a| is just the sign of a: 1 or −1"
    },
    {
     "at": "strat5",
     "word": "patterns",
     "kind": "good",
     "text": "Only the sign patterns matter"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Check each sign pattern",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "negative",
     "text": "Sum is 0 → not all the same sign"
    },
    {
     "at": "s2",
     "word": "positive",
     "n": 1,
     "text": "Patterns: + + −  or  − − +"
    },
    {
     "at": "s3",
     "word": "which",
     "text": "+ + −: 1 + 1 − 1 = 1"
    },
    {
     "at": "s4",
     "word": "zero",
     "text": "abc < 0 adds −1: total 0"
    },
    {
     "at": "s5",
     "word": "Zero",
     "text": "− − +: −1, and abc > 0 adds +1: total 0"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(A) 0 only"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Try real numbers",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "three",
     "text": "1, 2, −3"
    },
    {
     "at": "chk2",
     "word": "zero",
     "text": "1 + 1 − 1 − 1 = 0"
    },
    {
     "at": "chk3",
     "word": "three",
     "text": "−1, −2, 3: −1 − 1 + 1 + 1 = 0"
    },
    {
     "at": "chk4",
     "word": "checks",
     "kind": "good",
     "text": "0 both times  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "four",
     "kind": "warn",
     "text": "✗ Every fraction = 1 → 4? They can't all be positive"
    },
    {
     "at": "m2",
     "word": "minus",
     "kind": "warn",
     "text": "✗ Dropped the last term → 1 or −1, answer (B)"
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
     "word": "zero",
     "kind": "bullet",
     "text": "x, y, z nonzero, x + y + z = 0"
    },
    {
     "at": "try2",
     "word": "take",
     "kind": "bullet",
     "text": "Possible values of x/|x| + y/|y| + z/|z|?"
    },
    {
     "at": "ans1",
     "word": "positive",
     "text": "+ + − → 1,   − − + → −1"
    },
    {
     "at": "ans2",
     "word": "possible",
     "kind": "answer",
     "text": "1 or −1"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "matters",
     "kind": "good",
     "text": "Endless cases? Find what really matters."
    },
    {
     "at": "recap",
     "word": "signs",
     "kind": "note",
     "text": "Here, only the signs mattered."
    }
   ]
  }
 ]
};
