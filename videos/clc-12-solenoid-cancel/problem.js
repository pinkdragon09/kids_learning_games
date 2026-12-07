window.PROBLEM = {
 "title": "Cancel a Solenoid's Field",
 "text": [
  "A long solenoid: N turns, length L, current I.",
  "At its end face, the field is half the center field.",
  "A tiny solenoid (same N, length L/50) sits at that face.",
  "What current gives zero net field at its center?"
 ],
 "plan": "B = μ₀NI/L, end = half → set equal",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "B_end = ½ · μ₀NI / L"
  },
  {
   "at": "s2",
   "eq": "B_small = μ₀N·I_s / (L/50) = 50·μ₀N·I_s / L"
  },
  {
   "at": "s3",
   "eq": "50·I_s = ½·I  →  I_s = I/100"
  }
 ],
 "answer": "I_s = I / 100, opposite way",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 12"
};
