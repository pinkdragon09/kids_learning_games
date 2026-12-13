window.LESSON = {
 "title": "Five Right or Three Left: Fewest Jumps to 2023",
 "tag": "AMC 8  ·  2023 PROBLEM 18",
 "cover": true,
 "badge": "STRATEGY: Order doesn't matter: count each kind of jump",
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
     "word": "right",
     "n": 1,
     "kind": "note",
     "text": "+5 or −3 per jump: fewest jumps to +2023?"
    },
    {
     "at": "q1",
     "word": "pads",
     "kind": "bullet",
     "text": "A long line of lily pads"
    },
    {
     "at": "q2",
     "word": "left",
     "kind": "bullet",
     "text": "Each jump: 5 right or 3 left"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 405  (B) 407  (C) 409  (D) 411  (E) 413"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Order doesn't matter: count each kind of jump.",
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
     "text": "✗ Simulating hundreds of jumps"
    },
    {
     "at": "strat4",
     "word": "equal",
     "kind": "good",
     "text": "5 × right − 3 × left = 2023"
    },
    {
     "at": "strat5",
     "word": "few",
     "n": 1,
     "kind": "good",
     "text": "As few left jumps as possible"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Try 0, 1, 2, … left jumps",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "multiple",
     "text": "0 left: 2023 is not a multiple of 5"
    },
    {
     "at": "s2",
     "word": "four",
     "text": "Each left jump adds 3: 2026, 2029, 2032, 2035"
    },
    {
     "at": "s3",
     "word": "seven",
     "text": "4 left: 2035 = 5 × 407"
    },
    {
     "at": "s4",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 407 + 4 = 411"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Run the jumps",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "twenty",
     "text": "407 × 5 − 4 × 3 = 2035 − 12 = 2023"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "Fewer left jumps never land  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "rounding",
     "kind": "warn",
     "text": "✗ 2023 ÷ 5 ≈ 405 doesn't land exactly"
    },
    {
     "at": "m2",
     "word": "wastes",
     "kind": "warn",
     "text": "✗ Pairs of +5 −3 waste jumps"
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
     "word": "left",
     "kind": "bullet",
     "text": "Jumps: 4 right or 3 left"
    },
    {
     "at": "try2",
     "word": "fifty",
     "kind": "bullet",
     "text": "Fewest jumps to +50?"
    },
    {
     "at": "ans1",
     "word": "six",
     "text": "2 left: 50 + 6 = 56 = 4 × 14"
    },
    {
     "at": "ans2",
     "word": "sixteen",
     "kind": "answer",
     "text": "14 + 2 = 16 jumps"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "kind",
     "kind": "good",
     "text": "Order doesn't matter? Count each kind of move."
    },
    {
     "at": "recap",
     "word": "backward",
     "kind": "note",
     "text": "Use as few backward moves as possible."
    },
    {
     "at": "recap2",
     "word": "divisibility",
     "kind": "note",
     "text": "The key test: divisibility."
    }
   ]
  }
 ]
};
