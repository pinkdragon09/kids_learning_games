window.PROBLEM = {
 "title": "Find the Heater's Resistance",
 "text": [
  "A 120 V heater is 80% efficient.",
  "In 20 minutes it heats 200 g of aluminum (c = 0.90 J/g·°C)",
  "from 20 °C to 70 °C. Find its resistance."
 ],
 "plan": "heat → electrical energy → power → R = V²/P",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "Q = 200 × 0.90 × 50 = 9000 J"
  },
  {
   "at": "s2",
   "eq": "E = 9000 ÷ 0.80 = 11 250 J"
  },
  {
   "at": "s3",
   "eq": "P = 11 250 ÷ 1200 s = 9.375 W"
  },
  {
   "at": "s4",
   "eq": "R = 120² ÷ 9.375"
  }
 ],
 "answer": "R = 1536 Ω",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 16"
};
