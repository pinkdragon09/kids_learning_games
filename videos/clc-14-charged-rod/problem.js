window.PROBLEM = {
 "title": "Force From a Charged Rod",
 "text": [
  "A 50 cm rod carries 10 mC spread evenly.",
  "A +1.0 nC charge sits on the rod's axis, 5 cm past one end.",
  "Find the force on it."
 ],
 "plan": "F = kQq / [d(d + L)]",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "d = 0.05 m,  d + L = 0.55 m"
  },
  {
   "at": "s2",
   "eq": "kQq = 8.99×10⁹ × 0.01 × 10⁻⁹ ≈ 0.0899"
  },
  {
   "at": "s3",
   "eq": "F = 0.0899 ÷ (0.05 × 0.55)"
  }
 ],
 "answer": "F ≈ 3.27 N, away from rod",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 14",
 "check": "Far away (d ≫ L) it becomes kQq/d², a point charge"
};
