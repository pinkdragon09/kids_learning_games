window.PROBLEM = {
 "title": "A Capacitor Half Full of Plastic",
 "text": [
  "A parallel-plate capacitor has a 6 mm gap and C = 12 µF in air.",
  "A 2 mm slab with κ = 4 is slid in (4 mm of air remain).",
  "Find the new capacitance."
 ],
 "plan": "layers in series → effective gap",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "slab: 2 mm ÷ 4 = 0.5 mm of 'air'"
  },
  {
   "at": "s2",
   "eq": "d_eff = 4 + 0.5 = 4.5 mm"
  },
  {
   "at": "s3",
   "eq": "C = 12 µF × 6 ÷ 4.5"
  }
 ],
 "answer": "C = 16 µF",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 19",
 "check": "Filling the whole gap would give 4 × 12 = 48 µF"
};
