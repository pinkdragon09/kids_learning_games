window.PROBLEM = {
 "title": "Build Exactly 5.5 F",
 "text": [
  "You have capacitors of 1, 2, 3, 4 and 6 F.",
  "Using exactly four, build exactly 5.5 F.",
  "How must they be connected?"
 ],
 "plan": "parallel adds; series pair makes a fraction",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "2 F series 6 F = 12 ÷ 8 = 1.5 F"
  },
  {
   "at": "s2",
   "eq": "need 5.5 − 1.5 = 4 F = 1 F + 3 F"
  },
  {
   "at": "s3",
   "eq": "1.5 + 1 + 3 = 5.5 F  ✓"
  }
 ],
 "answer": "(2 F series 6 F) || 1 F || 3 F",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 22",
 "check": "Capacitors combine the opposite way from resistors"
};
