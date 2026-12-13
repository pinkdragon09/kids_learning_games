window.LESSON = {
 "title": "How Many Ways Up Six Stairs?",
 "tag": "AMC 8  ·  2010 PROBLEM 25",
 "cover": true,
 "badge": "STRATEGY: Start small and build up",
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
     "text": "Six stairs, 1, 2 or 3 at a time: how many ways?"
    },
    {
     "at": "q1",
     "word": "six",
     "kind": "bullet",
     "text": "A flight of 6 stairs"
    },
    {
     "at": "q2",
     "word": "one",
     "kind": "bullet",
     "text": "Jo takes 1, 2 or 3 stairs at a time"
    },
    {
     "at": "q2",
     "word": "example",
     "kind": "bullet",
     "text": "Example: 3, then 1, then 2"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 13  (B) 18  (C) 20  (D) 22  (E) 24"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't list every climb. Start small.",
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
     "text": "✗ Slow way: list every climb (easy to miss or repeat one)"
    },
    {
     "at": "strat4",
     "word": "below",
     "kind": "good",
     "text": "The last move came from 1, 2 or 3 stairs below"
    },
    {
     "at": "strat5",
     "word": "three",
     "kind": "good",
     "text": "Each count = the sum of the three before it"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Build up one stair at a time",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "two",
     "n": 1,
     "text": "Stair 1: 1 way · stair 2: 2 ways"
    },
    {
     "at": "s2",
     "word": "four",
     "text": "Stair 3: 4 ways (1+1+1, 1+2, 2+1, 3)"
    },
    {
     "at": "s3",
     "word": "seven",
     "text": "Stair 4: 1 + 2 + 4 = 7"
    },
    {
     "at": "s4",
     "word": "thirteen",
     "text": "Stair 5: 2 + 4 + 7 = 13"
    },
    {
     "at": "s5",
     "word": "twenty",
     "kind": "good",
     "text": "Stair 6: 4 + 7 + 13 = 24"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(E) 24 ways"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Sort by the number of 3-jumps",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "thirteen",
     "text": "No 3s: 1 + 5 + 6 + 1 = 13"
    },
    {
     "at": "chk3",
     "word": "ten",
     "text": "One 3: 10 ways"
    },
    {
     "at": "chk3",
     "word": "just",
     "text": "Two 3s: 1 way"
    },
    {
     "at": "chk4",
     "word": "Same",
     "kind": "good",
     "text": "13 + 10 + 1 = 24  ✓"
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
     "text": "✗ Forgot the jump of 3 at stair 3: 1, 2, 3, 6, 11, 20"
    },
    {
     "at": "m2",
     "word": "thirteen",
     "kind": "warn",
     "text": "✗ Added only the last two: 1, 2, 3, 5, 8, 13"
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
     "word": "frog",
     "kind": "bullet",
     "text": "A frog hops up 7 steps, 1 or 2 at a time"
    },
    {
     "at": "try2",
     "word": "ways",
     "kind": "bullet",
     "text": "How many ways to reach the top?"
    },
    {
     "at": "ans1",
     "word": "thirteen",
     "text": "1, 2, 3, 5, 8, 13, …"
    },
    {
     "at": "ans2",
     "word": "twenty",
     "kind": "answer",
     "text": "8 + 13 = 21 ways"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "small",
     "kind": "good",
     "text": "Counting gets big? Start small."
    },
    {
     "at": "recap",
     "word": "builds",
     "kind": "note",
     "text": "Find how each step builds from the ones before it."
    }
   ]
  }
 ]
};
