window.LESSON = {
 "title": "Can 10001 Be Two Primes?",
 "tag": "AMC 8  ·  2011 PROBLEM 24",
 "cover": true,
 "badge": "STRATEGY: Check odd and even first",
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
     "word": "prime",
     "kind": "note",
     "text": "10001 = prime + prime?"
    },
    {
     "at": "q2",
     "word": "ways",
     "kind": "bullet",
     "text": "In how many ways can 10001 be written as a sum of two primes?"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 0  (B) 1  (C) 2  (D) 3  (E) 4"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't test pairs. Check odd and even.",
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
     "text": "✗ Slow way: test pairs from over 1000 primes"
    },
    {
     "at": "strat4",
     "word": "odd",
     "kind": "good",
     "text": "Odd = odd + even, always"
    },
    {
     "at": "strat5",
     "word": "two",
     "n": 1,
     "kind": "good",
     "text": "The only even prime is 2, so one prime must be 2"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "One prime must be 2",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "even",
     "text": "10001 is odd → one part is even"
    },
    {
     "at": "s2",
     "word": "two",
     "text": "The only even prime is 2"
    },
    {
     "at": "s3",
     "word": "ninety",
     "text": "So 10001 = 2 + 9999"
    },
    {
     "at": "s4",
     "word": "nine",
     "n": 1,
     "text": "Digit sum 36 → divisible by 9"
    },
    {
     "at": "s5",
     "word": "prime",
     "kind": "good",
     "text": "9999 = 9 × 1111, not prime"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(A) 0 ways"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Try the idea on small numbers",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "six",
     "text": "11 = 2+9 = 3+8 = 4+7 = 5+6: one odd, one even each"
    },
    {
     "at": "chk3",
     "word": "either",
     "text": "Only 2 + 9 uses the even prime, and 9 isn't prime"
    },
    {
     "at": "chk4",
     "word": "eleven",
     "kind": "good",
     "text": "13 = 2 + 11 works: the test finds it at once  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "famous",
     "kind": "warn",
     "text": "✗ “Big numbers always split into two primes”: that guess is about even numbers"
    },
    {
     "at": "m2",
     "word": "nine",
     "n": 1,
     "kind": "warn",
     "text": "✗ 9999 looks prime? Test 3 and 9 first"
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
     "word": "ways",
     "kind": "bullet",
     "text": "2029 = prime + prime: how many ways?"
    },
    {
     "at": "try2",
     "word": "prime",
     "kind": "bullet",
     "text": "Fact: 2027 is prime"
    },
    {
     "at": "ans1",
     "word": "two",
     "n": 1,
     "text": "2029 is odd → 2 + 2027"
    },
    {
     "at": "ans2",
     "word": "exactly",
     "kind": "answer",
     "text": "Exactly 1 way"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "even",
     "kind": "good",
     "text": "Before testing cases, check odd and even."
    },
    {
     "at": "recap",
     "word": "everything",
     "kind": "note",
     "text": "Parity can rule out almost everything at once."
    }
   ]
  }
 ]
};
