window.LESSON = {
 "title": "How Long Is the Roll of Tape?",
 "tag": "AMC 8  ·  2024 PROBLEM 22",
 "cover": true,
 "badge": "STRATEGY: What stays the same?",
 "cta": {
  "top": "More problems on the channel",
  "big": "ALGEBRA ARCADE",
  "sub": "Free math games in your browser · no sign-up"
 },
 "scenes": [
  {
   "from": "hook", "section": "THE CHALLENGE",
   "diagram": { "w": 900, "h": 770, "parts": [] },
   "items": [
    { "at": "hook", "frac": 0.5, "kind": "note", "text": "If the tape is completely unrolled, about how long is it?" },
    { "at": "q1", "word": "four", "n": 1, "kind": "bullet", "text": "Roll of tape: 4 inches across" },
    { "at": "q2", "word": "ring", "kind": "bullet", "text": "Wrapped on a ring 2 inches across" },
    { "at": "q2", "word": "thick", "kind": "bullet", "text": "Tape is 0.015 inches thick" },
    { "at": "q3", "word": "nearest", "kind": "note", "text": "Nearest 100 in?  (A) 300  (B) 600  (C) 1200  (D) 1500  (E) 1800" }
   ]
  },
  {
   "from": "strat1", "section": "STRATEGY", "head": "Don't add up circles. Ask what stays the same.",
   "wide": true,
   "diagram": { "w": 1800, "h": 440, "parts": [] },
   "items": [
    { "at": "strat2", "kind": "warn", "text": "✗ Hard way: add up dozens of different circles" },
    { "at": "strat3", "word": "same", "kind": "good", "text": "Unrolling changes the shape, not the amount of tape" },
    { "at": "strat5", "word": "areas", "kind": "good", "text": "Area of the ring  =  area of the long strip" }
   ]
  },
  {
   "from": "s1", "section": "WORKED SOLUTION", "head": "Ring area = strip area",
   "diagram": { "w": 900, "h": 770, "parts": [] },
   "items": [
    { "at": "s1", "word": "minus", "text": "Ring = big circle − hole" },
    { "at": "s2", "word": "area", "text": "Big circle: r = 2, area 4π" },
    { "at": "s3", "word": "minus", "text": "Hole: r = 1, area π  →  ring = 3π in²" },
    { "at": "s4", "word": "length", "text": "Strip area = length × thickness" },
    { "at": "s5", "word": "equal", "text": "L × 0.015 = 3π" },
    { "at": "s6", "word": "hundred", "text": "L = 3π ÷ 0.015 = 200π" },
    { "at": "s7", "word": "eight", "kind": "good", "text": "200π ≈ 628 in  →  nearest 100: 600" },
    { "at": "s7", "word": "Answer", "kind": "answer", "text": "(B) 600 inches" }
   ]
  },
  {
   "from": "chk1", "section": "CHECK ANOTHER WAY", "head": "Layers × a typical layer",
   "diagram": { "w": 900, "h": 770, "parts": [] },
   "items": [
    { "at": "chk1", "word": "deep", "text": "Tape depth: 2 − 1 = 1 inch" },
    { "at": "chk2", "word": "layers", "text": "1 ÷ 0.015 ≈ 67 layers" },
    { "at": "chk3", "word": "typical", "text": "Middle layer: diameter 3, length 3π ≈ 9.4 in" },
    { "at": "chk4", "word": "thirty", "kind": "good", "text": "67 × 9.4 ≈ 630  ✓ matches 628" }
   ]
  },
  {
   "from": "m1", "section": "COMMON MISTAKE",
   "items": [
    { "at": "m1", "word": "hole", "kind": "warn", "text": "✗ Forgot the hole: 4π ÷ 0.015 ≈ 838 in, too long" },
    { "at": "m2", "word": "radius", "kind": "warn", "text": "✗ Diameter used as radius: 4 inches across means r = 2, not 4" }
   ]
  },
  {
   "from": "try", "section": "YOUR TURN", "pause": true,
   "diagram": { "w": 900, "h": 770, "parts": [] },
   "items": [
    { "at": "try", "word": "towel", "kind": "bullet", "text": "Paper towel roll 6 in across, on a tube 2 in across" },
    { "at": "try2", "word": "thick", "kind": "bullet", "text": "Paper 0.02 in thick: length to the nearest 100 in?" },
    { "at": "ans1", "word": "nine", "text": "Radii 3 and 1: area 9π − π = 8π in²" },
    { "at": "ans2", "word": "four", "text": "L = 8π ÷ 0.02 = 400π ≈ 1257" },
    { "at": "ans2", "word": "thirteen", "kind": "answer", "text": "About 1300 inches" }
   ]
  },
  {
   "from": "recap", "section": "RECAP",
   "items": [
    { "at": "recap", "word": "poured", "kind": "good", "text": "Rolled, folded, or poured? Ask what stays the same." },
    { "at": "recap", "word": "Here", "kind": "note", "text": "Here it was the area: one division instead of 67 circles." }
   ]
  }
 ]
};
