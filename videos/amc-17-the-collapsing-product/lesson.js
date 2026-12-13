window.LESSON = {
 "title": "98 Fractions That Collapse to 50/99",
 "tag": "AMC 8  ·  2019 PROBLEM 17",
 "cover": true,
 "badge": "STRATEGY: Let neighbors cancel",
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
     "word": "product",
     "kind": "note",
     "text": "98 factors, each just under 1: the product?"
    },
    {
     "at": "q1",
     "word": "factor",
     "kind": "bullet",
     "text": "Each factor: k(k + 2) / (k + 1)²"
    },
    {
     "at": "q2",
     "word": "ends",
     "kind": "bullet",
     "text": "From (1·3)/(2·2) to (98·100)/(99·99)"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 1/2  (B) 50/99  (C) 9800/9801  (D) 100/99  (E) 50"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Don't multiply. Let neighbors cancel.",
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
     "text": "✗ Slow way: multiply 98 fractions one by one"
    },
    {
     "at": "strat4",
     "word": "chains",
     "kind": "good",
     "text": "k/(k + 1) × (k + 2)/(k + 1): two chains"
    },
    {
     "at": "strat5",
     "word": "disappears",
     "kind": "good",
     "text": "Each top cancels a bottom next door"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Two chains that collapse",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "ninety",
     "text": "1/2 × 2/3 × 3/4 × … × 98/99"
    },
    {
     "at": "s2",
     "word": "nine",
     "text": "→ 1/99"
    },
    {
     "at": "s3",
     "word": "hundred",
     "text": "3/2 × 4/3 × … × 100/99"
    },
    {
     "at": "s4",
     "word": "fifty",
     "text": "→ 100/2 = 50"
    },
    {
     "at": "s5",
     "word": "fifty",
     "n": 1,
     "text": "1/99 × 50 = 50/99"
    },
    {
     "at": "s6",
     "word": "Answer",
     "kind": "answer",
     "text": "(B) 50/99"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Test it on two factors",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk2",
     "word": "thirds",
     "text": "3/4 × 8/9 = 24/36 = 2/3"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "Shortcut: 1/3 × 4/2 = 2/3  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "half",
     "kind": "warn",
     "text": "✗ “Each factor ≈ 1, so the product ≈ 1”: it's about ½"
    },
    {
     "at": "m2",
     "word": "answer",
     "kind": "warn",
     "text": "✗ Only the last factor: 9800/9801, answer (C)"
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
     "word": "stop",
     "kind": "bullet",
     "text": "Same product, stopping at (9·11)/(10·10)"
    },
    {
     "at": "try2",
     "word": "equal",
     "kind": "bullet",
     "text": "What does it equal?"
    },
    {
     "at": "ans1",
     "word": "two",
     "text": "Chains: 1/10 and 11/2"
    },
    {
     "at": "ans2",
     "word": "twenty",
     "kind": "answer",
     "text": "11/20"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "cancel",
     "kind": "good",
     "text": "Long product? Split each piece so neighbors cancel."
    },
    {
     "at": "recap",
     "word": "collapse",
     "kind": "note",
     "text": "Then watch it collapse."
    }
   ]
  }
 ]
};
