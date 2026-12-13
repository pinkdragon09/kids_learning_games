window.LESSON = {
 "title": "Area Between Two Circles from One Chord",
 "tag": "AMC 8  ·  2010 PROBLEM 19",
 "cover": true,
 "badge": "STRATEGY: You don't need either radius",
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
     "word": "area",
     "kind": "note",
     "text": "Two circles, one center: what's the area between them?"
    },
    {
     "at": "q1",
     "word": "touches",
     "kind": "bullet",
     "text": "Chord AD touches the inner circle at B"
    },
    {
     "at": "q2",
     "word": "ten",
     "kind": "bullet",
     "text": "AC = 10   (C is the center)"
    },
    {
     "at": "q2",
     "word": "sixteen",
     "kind": "bullet",
     "text": "Chord AD = 16"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 36π  (B) 49π  (C) 64π  (D) 81π  (E) 100π"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't find the radii. Find R² − r².",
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
     "text": "✗ Slow way: find r, then two areas, then subtract"
    },
    {
     "at": "strat3",
     "word": "squared",
     "n": 1,
     "kind": "good",
     "text": "Ring area = πR² − πr² = π(R² − r²)"
    },
    {
     "at": "strat5",
     "word": "triangle",
     "kind": "good",
     "text": "Right triangle: R² − r² = (half chord)²"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "One right triangle does it",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "minus",
     "text": "Ring = πR² − πr²"
    },
    {
     "at": "s2",
     "word": "right",
     "text": "CB ⟂ AD at B"
    },
    {
     "at": "s3",
     "word": "eight",
     "text": "So AB = 16 ÷ 2 = 8"
    },
    {
     "at": "s4",
     "word": "squared",
     "n": 1,
     "text": "AC² = AB² + BC²"
    },
    {
     "at": "s5",
     "word": "sixty",
     "kind": "good",
     "text": "R² − r² = AB² = 64"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 64π"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Find r after all",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "eight",
     "text": "Legs 8 and r, long side 10"
    },
    {
     "at": "chk2",
     "word": "six",
     "n": 1,
     "text": "r² = 100 − 64 = 36, so r = 6"
    },
    {
     "at": "chk3",
     "word": "thirty",
     "text": "Areas 100π and 36π"
    },
    {
     "at": "chk4",
     "word": "Same",
     "kind": "good",
     "text": "100π − 36π = 64π  ✓"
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
     "text": "✗ Whole chord as the leg: 16² → 256π, not a choice"
    },
    {
     "at": "m2",
     "word": "small",
     "kind": "warn",
     "text": "✗ Stopped at the small circle: 36π is (A), not the ring"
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
     "word": "twenty",
     "kind": "bullet",
     "text": "Chord 24 long, touching the small circle"
    },
    {
     "at": "try2",
     "word": "area",
     "kind": "bullet",
     "text": "Area between the circles?"
    },
    {
     "at": "ans1",
     "word": "twelve",
     "text": "Half chord 12: R² − r² = 12² = 144"
    },
    {
     "at": "ans2",
     "word": "hundred",
     "kind": "answer",
     "text": "144π"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "squares",
     "kind": "good",
     "text": "Need a difference of squares? Look for a right triangle."
    },
    {
     "at": "recap",
     "word": "hands",
     "kind": "note",
     "text": "Here: R² − r² = (half chord)², no radius needed."
    }
   ]
  }
 ]
};
