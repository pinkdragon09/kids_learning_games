window.PROBLEM = {
 "title": "Heat Steel Until It Grows",
 "text": [
  "A 10 cm³ steel cube (7.85 g/cm³, c = 0.47 J/g·°C, α = 12 × 10⁻⁶ /°C)",
  "is heated by a 20 V, 4 Ω heater that is 75% efficient.",
  "How long until its volume grows by 0.9%?"
 ],
 "plan": "ΔV/V = 3αΔT → heat → power → time",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "ΔT = 0.009 ÷ (3 × 12×10⁻⁶) = 250 °C"
  },
  {
   "at": "s2",
   "eq": "Q = 78.5 g × 0.47 × 250 ≈ 9224 J"
  },
  {
   "at": "s3",
   "eq": "P = 0.75 × 20² ÷ 4 = 75 W"
  },
  {
   "at": "s4",
   "eq": "t = 9224 ÷ 75"
  }
 ],
 "answer": "t ≈ 123 s",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 17",
 "check": "Volume expansion uses 3α (three directions)"
};
