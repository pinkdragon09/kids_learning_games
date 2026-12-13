window.LESSON = {
 "title": "Nine Cards, Three Groups, Equal Sums",
 "tag": "AMC 8  ·  2023 PROBLEM 21",
 "cover": true,
 "badge": "STRATEGY: Target sum first, then the biggest card",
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
     "word": "ways",
     "kind": "note",
     "text": "Cards 1–9 into three groups of 3, equal sums"
    },
    {
     "at": "q2",
     "word": "sum",
     "kind": "bullet",
     "text": "Three groups of 3 cards, same sum"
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
   "head": "Target sum first, then the biggest card.",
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
     "text": "✗ Trying splits at random"
    },
    {
     "at": "strat4",
     "word": "fifteen",
     "kind": "good",
     "text": "45 ÷ 3 = 15 per group"
    },
    {
     "at": "strat5",
     "word": "six",
     "kind": "good",
     "text": "The 9 needs partners adding to 6"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Place 9, then 8",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "four",
     "text": "9 + {1, 5}  or  9 + {2, 4}"
    },
    {
     "at": "s3",
     "word": "way",
     "text": "Case 1: {9,1,5} {8,3,4} {2,6,7}"
    },
    {
     "at": "s4",
     "word": "left",
     "text": "Case 2: {9,2,4} {8,1,6} {3,5,7}"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 2 ways"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Add up every group",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "fifteen",
     "text": "Every group sums to 15"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "Only two choices for 9's partners  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "labeled",
     "kind": "warn",
     "text": "✗ Reordering groups isn't a new way"
    },
    {
     "at": "m2",
     "word": "first",
     "kind": "warn",
     "text": "✗ Starting with small cards"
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
     "word": "sums",
     "kind": "bullet",
     "text": "Cards 1–6 into two groups of 3, equal sums"
    },
    {
     "at": "try2",
     "word": "ways",
     "kind": "bullet",
     "text": "How many ways?"
    },
    {
     "at": "ans1",
     "word": "twenty",
     "text": "1 + 2 + … + 6 = 21"
    },
    {
     "at": "ans2",
     "word": "zero",
     "kind": "answer",
     "text": "21 is odd: 0 ways"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "target",
     "kind": "good",
     "text": "Equal groups? Find the target sum first."
    },
    {
     "at": "recap",
     "word": "biggest",
     "kind": "note",
     "text": "Place the most limited piece first."
    },
    {
     "at": "recap2",
     "word": "way",
     "kind": "note",
     "text": "The target can show there's no way at all."
    }
   ]
  }
 ]
};
