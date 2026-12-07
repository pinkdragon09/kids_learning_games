window.PROBLEM = {
 "title": "Joining Capacitors the Wrong Way Round",
 "text": [
  "C1 = 6 µF is charged to 10 V; C2 = 4 µF to 5 V.",
  "They are disconnected, then joined + to − (opposite polarity).",
  "What is the final voltage?"
 ],
 "plan": "charges → subtract (opposite) → V = Q/C_total",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "Q₁ = 6 × 10 = 60 µC,  Q₂ = 4 × 5 = 20 µC"
  },
  {
   "at": "s2",
   "eq": "Q = 60 − 20 = 40 µC"
  },
  {
   "at": "s3",
   "eq": "V = 40 µC ÷ (6 + 4) µF"
  }
 ],
 "answer": "V = 4 V",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 18",
 "check": "Joined the same way: (60 + 20) ÷ 10 = 8 V"
};
