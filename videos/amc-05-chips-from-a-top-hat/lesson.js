window.LESSON = {
 "title": "Red or Green: Which Chips Run Out First?",
 "tag": "AMC 8  ·  2016 PROBLEM 21",
 "cover": true,
 "badge": "STRATEGY: Finish the drawing",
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
     "word": "reds",
     "kind": "note",
     "text": "Draw until one color runs out: which runs out first?"
    },
    {
     "at": "q1",
     "word": "three",
     "kind": "bullet",
     "text": "3 red chips and 2 green chips"
    },
    {
     "at": "q2",
     "word": "without",
     "kind": "bullet",
     "text": "Draw one at a time, no putting back"
    },
    {
     "at": "q2",
     "word": "greens",
     "kind": "bullet",
     "text": "Stop when all 3 reds or both greens are out"
    },
    {
     "at": "q3",
     "word": "probability",
     "kind": "note",
     "text": "P(reds first)?  (A) 3/10  (B) 2/5  (C) 1/2  (D) 3/5  (E) 7/10"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't track the tree. Finish the drawing.",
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
     "text": "✗ Slow way: a tree that stops after 2, 3 or 4 draws"
    },
    {
     "at": "strat3",
     "word": "empty",
     "kind": "good",
     "text": "Keep drawing until the hat is empty"
    },
    {
     "at": "strat5",
     "word": "green",
     "kind": "good",
     "text": "Reds first  ⇔  the last chip is green"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Look at the last chip",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "order",
     "text": "Draw all 5 chips in a row"
    },
    {
     "at": "s2",
     "word": "green",
     "text": "Last chip green → reds finished first"
    },
    {
     "at": "s3",
     "word": "red",
     "text": "Last chip red → greens finished first"
    },
    {
     "at": "s4",
     "word": "equally",
     "text": "Each chip is equally likely to be last"
    },
    {
     "at": "s5",
     "word": "Answer",
     "kind": "answer",
     "text": "(B) 2/5"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Count all 10 arrangements",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "ten",
     "text": "C(5, 2) = 10 places for the greens"
    },
    {
     "at": "chk2",
     "word": "last",
     "text": "A green in the last spot: 4 ways"
    },
    {
     "at": "chk4",
     "word": "same",
     "kind": "good",
     "text": "4/10 = 2/5  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "more",
     "kind": "warn",
     "text": "✗ “More reds, so reds finish first”: 3 reds take longer"
    },
    {
     "at": "m2",
     "word": "greens",
     "kind": "warn",
     "text": "✗ 3/5 is the chance the greens finish first"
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
     "word": "blue",
     "kind": "bullet",
     "text": "4 blue marbles and 1 yellow marble"
    },
    {
     "at": "try2",
     "word": "chance",
     "kind": "bullet",
     "text": "P(all 4 blues come out before the yellow)?"
    },
    {
     "at": "ans1",
     "word": "last",
     "text": "Blues first ⇔ the last marble is yellow"
    },
    {
     "at": "ans2",
     "word": "five",
     "kind": "answer",
     "text": "1/5"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "end",
     "kind": "good",
     "text": "Game stops early? Imagine it running to the end."
    },
    {
     "at": "recap",
     "word": "last",
     "kind": "note",
     "text": "Often the last item decides everything."
    }
   ]
  }
 ]
};
