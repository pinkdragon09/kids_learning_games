window.LESSON = {
 "title": "How Many 5s Divide 98! + 99! + 100!?",
 "tag": "AMC 8  ·  2017 PROBLEM 19",
 "cover": true,
 "badge": "STRATEGY: Factor out the common part",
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
     "word": "fives",
     "kind": "note",
     "text": "How many 5s divide 98! + 99! + 100!?"
    },
    {
     "at": "q1",
     "word": "product",
     "kind": "bullet",
     "text": "M! = 1 × 2 × 3 × … × M"
    },
    {
     "at": "q2",
     "word": "largest",
     "kind": "bullet",
     "text": "Largest n with 5ⁿ dividing 98! + 99! + 100!"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 23  (B) 24  (C) 25  (D) 26  (E) 27"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Find what the terms share.",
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
     "text": "✗ Fives in a sum don't simply add up"
    },
    {
     "at": "strat4",
     "word": "product",
     "kind": "good",
     "text": "Pull out 98!: the sum becomes a product"
    },
    {
     "at": "strat5",
     "word": "add",
     "kind": "good",
     "text": "In a product, the 5s add up"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Factor out 98!, then count",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "hundred",
     "n": 1,
     "text": "99! = 99 × 98!,  100! = 100 × 99!"
    },
    {
     "at": "s2",
     "word": "thousand",
     "text": "Sum = 98! × (1 + 99 + 9900) = 98! × 10,000"
    },
    {
     "at": "s3",
     "word": "multiples",
     "text": "Multiples of 5 up to 98: 19"
    },
    {
     "at": "s4",
     "word": "two",
     "text": "25, 50, 75 add one more each: 19 + 3 = 22"
    },
    {
     "at": "s5",
     "word": "four",
     "n": 1,
     "text": "10,000 = 10⁴ → 4 more 5s"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 26"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Test the trick on 3! + 4! + 5!",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "fifty",
     "text": "6 + 24 + 120 = 150"
    },
    {
     "at": "chk3",
     "word": "fifty",
     "text": "3! × (1 + 4 + 20) = 6 × 25 = 150"
    },
    {
     "at": "chk4",
     "word": "works",
     "kind": "good",
     "text": "Same number, and 25 = 5 × 5 is in plain sight  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "twenty",
     "kind": "warn",
     "text": "✗ Counted the 5s in 100! alone → 24, answer (B)"
    },
    {
     "at": "m2",
     "word": "three",
     "kind": "warn",
     "text": "✗ Forgot 25, 50, 75 hold two 5s each → 23, answer (A)"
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
     "text": "Largest n with 5ⁿ dividing 23! + 24!"
    },
    {
     "at": "try2",
     "word": "common",
     "kind": "bullet",
     "text": "Pull out the common factor first"
    },
    {
     "at": "ans1",
     "word": "five",
     "text": "23! × (1 + 24) = 23! × 25"
    },
    {
     "at": "ans2",
     "word": "six",
     "kind": "answer",
     "text": "n = 4 + 2 = 6"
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
     "text": "Terms share a big piece? Factor it out."
    },
    {
     "at": "recap",
     "word": "count",
     "kind": "note",
     "text": "A sum becomes a product, and products are easy to count."
    }
   ]
  }
 ]
};
