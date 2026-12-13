window.LESSON = {
 "title": "Two Dice Rolls: Is the First at Least the Second?",
 "tag": "AMC 8  ·  2011 PROBLEM 18",
 "cover": true,
 "badge": "STRATEGY: Use symmetry, then count the ties",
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
     "word": "second",
     "kind": "note",
     "text": "Roll twice: P(first ≥ second)?"
    },
    {
     "at": "q1",
     "word": "twice",
     "kind": "bullet",
     "text": "A fair 6-sided die, rolled twice"
    },
    {
     "at": "q2",
     "word": "equal",
     "kind": "bullet",
     "text": "First ≥ second"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 1/6  (B) 5/12  (C) 1/2  (D) 7/12  (E) 5/6"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Use symmetry, then count the ties.",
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
     "text": "✗ Checking all 36 pairs one by one"
    },
    {
     "at": "strat4",
     "word": "mirror",
     "kind": "good",
     "text": "First bigger ↔ second bigger: mirror images"
    },
    {
     "at": "strat5",
     "word": "ties",
     "kind": "good",
     "text": "Equally likely, so count only the ties"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Ties, then split the rest",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "sixth",
     "text": "Ties: 6/36 = 1/6"
    },
    {
     "at": "s2",
     "word": "evenly",
     "text": "The other 5/6 splits evenly"
    },
    {
     "at": "s3",
     "word": "twelfths",
     "text": "First bigger: 5/12"
    },
    {
     "at": "s4",
     "word": "Answer",
     "kind": "answer",
     "text": "(D) 5/12 + 2/12 = 7/12"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Count the grid",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "six",
     "n": 1,
     "text": "First roll k → k pairs work"
    },
    {
     "at": "chk3",
     "word": "twelfths",
     "kind": "good",
     "text": "1 + 2 + … + 6 = 21, 21/36 = 7/12  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "ties",
     "kind": "warn",
     "text": "✗ Forgot the ties: 5/12, answer (B)"
    },
    {
     "at": "m2",
     "word": "half",
     "kind": "warn",
     "text": "✗ Guessing 1/2: ties push it higher"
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
     "word": "four",
     "kind": "bullet",
     "text": "A fair 4-sided die, rolled twice"
    },
    {
     "at": "try2",
     "word": "strictly",
     "kind": "bullet",
     "text": "P(first > second)?"
    },
    {
     "at": "ans1",
     "word": "evenly",
     "text": "Ties 4/16 = 1/4, the rest splits evenly"
    },
    {
     "at": "ans2",
     "word": "eighths",
     "kind": "answer",
     "text": "½ × ¾ = 3/8"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "likely",
     "kind": "good",
     "text": "Mirror-image cases are equally likely."
    },
    {
     "at": "recap",
     "word": "ties",
     "kind": "note",
     "text": "Count only what's left over, like the ties."
    },
    {
     "at": "recap2",
     "word": "symmetry",
     "kind": "note",
     "text": "Symmetry shrinks the counting job."
    }
   ]
  }
 ]
};
