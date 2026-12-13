window.LESSON = {
 "title": "216 Sprinters, 6 Lanes: How Many Races?",
 "tag": "AMC 8  ·  2016 PROBLEM 18",
 "cover": true,
 "badge": "STRATEGY: Count the losers, not the races",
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
     "word": "champion",
     "kind": "note",
     "text": "216 sprinters, 6 lanes: races to find a champion?"
    },
    {
     "at": "q1",
     "word": "race",
     "kind": "bullet",
     "text": "216 sprinters"
    },
    {
     "at": "q2",
     "word": "later",
     "kind": "bullet",
     "text": "6 per race; 5 losers out, the winner races again"
    },
    {
     "at": "q3",
     "word": "choices",
     "kind": "note",
     "text": "(A) 36  (B) 42  (C) 43  (D) 60  (E) 72"
    }
   ]
  },
  {
   "from": "strat1",
   "section": "STRATEGY",
   "head": "Count the losers, not the races.",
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
     "text": "✗ Tracking rounds gets messy"
    },
    {
     "at": "strat4",
     "word": "five",
     "kind": "good",
     "text": "Every race removes exactly 5"
    },
    {
     "at": "strat5",
     "word": "champion",
     "kind": "good",
     "text": "Everyone but the champion is removed"
    }
   ]
  },
  {
   "from": "s1",
   "section": "WORKED SOLUTION",
   "head": "Eliminations ÷ 5",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "s1",
     "word": "eliminated",
     "text": "216 − 1 = 215 eliminations"
    },
    {
     "at": "s2",
     "word": "five",
     "text": "5 per race"
    },
    {
     "at": "s3",
     "word": "Answer",
     "kind": "answer",
     "text": "(C) 215 ÷ 5 = 43"
    }
   ]
  },
  {
   "from": "chk1",
   "section": "CHECK ANOTHER WAY",
   "head": "Round by round",
   "diagram": {
    "w": 900,
    "h": 770,
    "parts": []
   },
   "items": [
    {
     "at": "chk1",
     "word": "winners",
     "text": "216 → 36 winners: 36 races"
    },
    {
     "at": "chk2",
     "word": "final",
     "text": "36 → 6: 6 races, then 1 final"
    },
    {
     "at": "chk3",
     "word": "checks",
     "kind": "good",
     "text": "36 + 6 + 1 = 43  ✓"
    }
   ]
  },
  {
   "from": "m1",
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "word": "again",
     "kind": "warn",
     "text": "✗ 216 ÷ 6 = 36: winners race again"
    },
    {
     "at": "m2",
     "word": "five",
     "kind": "warn",
     "text": "✗ Only 5 leave each race, not 6"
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
     "text": "100 players, 4 per game"
    },
    {
     "at": "try2",
     "word": "champion",
     "kind": "bullet",
     "text": "3 out per game: games until one champion?"
    },
    {
     "at": "ans1",
     "word": "three",
     "text": "99 eliminations, 3 per game"
    },
    {
     "at": "ans2",
     "word": "thirty",
     "kind": "answer",
     "text": "99 ÷ 3 = 33 games"
    }
   ]
  },
  {
   "from": "recap",
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "word": "removed",
     "kind": "good",
     "text": "Same number removed each round? Count removals."
    },
    {
     "at": "recap2",
     "word": "once",
     "kind": "note",
     "text": "Everyone but the champion leaves exactly once."
    }
   ]
  }
 ]
};
