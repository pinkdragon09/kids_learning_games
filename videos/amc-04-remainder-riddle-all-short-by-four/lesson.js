window.LESSON = {
 "title": "The Remainder Riddle: All Short by Four",
 "tag": "AMC 8  ·  2018 PROBLEM 21",
 "cover": true,
 "badge": "STRATEGY: Look at how short each remainder is",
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
     "word": "shortcut",
     "kind": "note",
     "text": "Three remainders at once: is there a shortcut?"
    },
    {
     "at": "q1",
     "word": "three",
     "kind": "bullet",
     "text": "Positive three-digit integers"
    },
    {
     "at": "q2",
     "word": "two",
     "kind": "bullet",
     "text": "÷ 6 leaves 2"
    },
    {
     "at": "q2",
     "word": "five",
     "kind": "bullet",
     "text": "÷ 9 leaves 5"
    },
    {
     "at": "q2",
     "word": "seven",
     "kind": "bullet",
     "text": "÷ 11 leaves 7"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "How many?  (A) 1  (B) 2  (C) 3  (D) 4  (E) 5"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't test numbers. Look at the gaps.",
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
     "text": "✗ Slow way: test 900 numbers against 3 conditions"
    },
    {
     "at": "strat4",
     "word": "all",
     "kind": "good",
     "text": "Every remainder is 4 short of its divisor"
    },
    {
     "at": "strat5",
     "word": "four",
     "kind": "good",
     "text": "So n + 4 divides evenly by 6, 9 and 11"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "n + 4 is a multiple of 198",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "multiple",
     "text": "n + 4 is a multiple of 6, 9 and 11"
    },
    {
     "at": "s2",
     "word": "least",
     "text": "Least common multiple:"
    },
    {
     "at": "s3",
     "word": "eighteen",
     "text": "LCM(6, 9) = 18, and 18 × 11 = 198"
    },
    {
     "at": "s4",
     "word": "less",
     "text": "n = 198k − 4"
    },
    {
     "at": "s5",
     "word": "eighty",
     "n": 1,
     "kind": "good",
     "text": "194, 392, 590, 788, 986"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(E) 5 numbers"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Test one the slow way",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "six",
     "text": "194 = 6 × 32 + 2   and   194 = 9 × 21 + 5"
    },
    {
     "at": "chk3",
     "word": "seventeen",
     "text": "194 = 11 × 17 + 7"
    },
    {
     "at": "chk4",
     "word": "never",
     "kind": "good",
     "text": "+198 keeps every remainder  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "ninety",
     "kind": "warn",
     "text": "✗ 6 × 9 × 11 = 594 is not the LCM: finds only 590, answer (A)"
    },
    {
     "at": "m2",
     "word": "four",
     "kind": "warn",
     "text": "✗ Forgot the −4: multiples of 198 leave remainder 0"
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
     "text": "÷ 4 leaves 3,  ÷ 5 leaves 4,  ÷ 6 leaves 5"
    },
    {
     "at": "try2",
     "word": "many",
     "kind": "bullet",
     "text": "How many three-digit numbers?"
    },
    {
     "at": "ans1",
     "word": "sixty",
     "text": "All 1 short: n + 1 is a multiple of 60"
    },
    {
     "at": "ans2",
     "word": "fifteen",
     "kind": "answer",
     "text": "119, 179, …, 959: 15 numbers"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "divisor",
     "kind": "good",
     "text": "Messy remainders? Compare each to its divisor."
    },
    {
     "at": "recap",
     "word": "gap",
     "kind": "note",
     "text": "A shared gap turns three conditions into one multiple."
    }
   ]
  }
 ]
};
