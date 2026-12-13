window.LESSON = {
 "title": "Six Numbers in a Row Add to 2013",
 "tag": "AMC 8  ·  2013 PROBLEM 17",
 "cover": true,
 "badge": "STRATEGY: Work from the middle",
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
     "word": "biggest",
     "kind": "note",
     "text": "Six numbers in a row add to 2013: the biggest?"
    },
    {
     "at": "q1",
     "word": "consecutive",
     "kind": "bullet",
     "text": "Six consecutive positive integers"
    },
    {
     "at": "q1",
     "word": "thirteen",
     "n": 1,
     "kind": "bullet",
     "text": "Their sum is 2013"
    },
    {
     "at": "q2",
     "word": "choices",
     "kind": "note",
     "text": "Largest?  (A) 335  (B) 338  (C) 340  (D) 345  (E) 350"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't start at the end. Start in the middle.",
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
     "text": "✗ Slow way: n + (n+1) + … + (n+5) = 2013"
    },
    {
     "at": "strat4",
     "word": "average",
     "kind": "good",
     "text": "Numbers in a row balance around their average"
    },
    {
     "at": "strat5",
     "word": "six",
     "kind": "good",
     "text": "Total ÷ 6 = the center, then count outward"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Find the center, count out",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "half",
     "text": "2013 ÷ 6 = 335.5"
    },
    {
     "at": "s2",
     "word": "fourth",
     "text": "Center: between the 3rd and 4th numbers"
    },
    {
     "at": "s3",
     "word": "six",
     "text": "3rd = 335, 4th = 336"
    },
    {
     "at": "s4",
     "word": "eight",
     "text": "5th = 337, 6th = 338"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(B) 338"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Add them in pairs",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "eight",
     "text": "333 + 338"
    },
    {
     "at": "chk2",
     "word": "seventy",
     "text": "Every outside-in pair makes 671"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "3 × 671 = 2013  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "largest",
     "kind": "warn",
     "text": "✗ Stopped at 335: that's near the middle, answer (A)"
    },
    {
     "at": "m2",
     "word": "nine",
     "kind": "warn",
     "text": "✗ Counted 3 up from 336: 339 isn't a choice"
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
     "word": "five",
     "kind": "bullet",
     "text": "Five consecutive whole numbers add to 2025"
    },
    {
     "at": "try2",
     "word": "largest",
     "kind": "bullet",
     "text": "The largest?"
    },
    {
     "at": "ans1",
     "word": "middle",
     "text": "2025 ÷ 5 = 405 is the middle number"
    },
    {
     "at": "ans2",
     "word": "seven",
     "kind": "answer",
     "text": "403, 404, 405, 406, 407 → 407"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "middle",
     "kind": "good",
     "text": "Numbers in a row? Start from the middle."
    },
    {
     "at": "recap",
     "word": "center",
     "kind": "note",
     "text": "The average sits right at the center."
    }
   ]
  }
 ]
};
