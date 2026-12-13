window.LESSON = {
 "title": "Three Squares in a 3322 × 2020 Rectangle",
 "tag": "AMC 8  ·  2020 PROBLEM 25",
 "cover": true,
 "badge": "STRATEGY: Name one unknown and chase lengths",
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
     "word": "middle",
     "kind": "note",
     "text": "3 squares + 2 rectangles: the middle square?"
    },
    {
     "at": "q1",
     "word": "squares",
     "kind": "bullet",
     "text": "R₁, R₂, S₁, S₂, S₃ form one rectangle"
    },
    {
     "at": "q2",
     "word": "high",
     "kind": "bullet",
     "text": "3322 wide, 2020 high"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 651  (B) 655  (C) 656  (D) 662  (E) 666"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Name a few lengths, chase the rest.",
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
     "text": "✗ Five unknown shapes"
    },
    {
     "at": "strat4",
     "word": "side",
     "kind": "good",
     "text": "S₂ side s; rectangle heights p (bottom), q (top)"
    },
    {
     "at": "strat5",
     "word": "compare",
     "kind": "good",
     "text": "Write all lengths with s, p, q; compare width and height"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Chase the lengths",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "plus",
     "text": "S₁ side = s + q"
    },
    {
     "at": "s2",
     "word": "plus",
     "text": "S₃ side = p + s"
    },
    {
     "at": "s3",
     "word": "twenty",
     "text": "Height: p + s + q = 2020"
    },
    {
     "at": "s5",
     "word": "twenty",
     "text": "Width: (s + q) + s + (p + s) = 2s + 2020"
    },
    {
     "at": "s6",
     "word": "hundred",
     "text": "2s = 3322 − 2020 = 1302"
    },
    {
     "at": "s7",
     "word": "Answer",
     "kind": "answer",
     "text": "(A) s = 651"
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
     "word": "nine",
     "text": "p = 700, q = 669"
    },
    {
     "at": "chk2",
     "word": "middle",
     "text": "S₁ = 1320, S₂ = 651, S₃ = 1351"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "1320 + 651 + 1351 = 3322  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "height",
     "kind": "warn",
     "text": "✗ Assuming the rectangles match in height"
    },
    {
     "at": "m2",
     "word": "stopping",
     "kind": "warn",
     "text": "✗ 3322 − 2020 = 1302 is 2s, not s"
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
     "word": "high",
     "kind": "bullet",
     "text": "Same layout: 1000 wide, 700 high"
    },
    {
     "at": "try2",
     "word": "middle",
     "kind": "bullet",
     "text": "Side of the middle square?"
    },
    {
     "at": "ans1",
     "word": "thousand",
     "text": "2s + 700 = 1000"
    },
    {
     "at": "ans2",
     "word": "fifty",
     "kind": "answer",
     "text": "2s = 300 → s = 150"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "chase",
     "kind": "good",
     "text": "Many unknown lengths? Name a few, chase the rest."
    },
    {
     "at": "recap",
     "word": "measure",
     "kind": "note",
     "text": "Then compare two ways to measure."
    }
   ]
  }
 ]
};
