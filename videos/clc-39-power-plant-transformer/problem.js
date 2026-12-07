window.PROBLEM = {
 "title": "From Power Plant to Power Line",
 "text": [
  "A 100 MW power plant generates at 20 kV.",
  "A transformer raises it to 240 kV for the line.",
  "Find the turns ratio and the current before and after."
 ],
 "plan": "turns ratio = voltage ratio; I = P/V",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "N₁ : N₂ = 20 : 240 = 1 : 12"
  },
  {
   "at": "s2",
   "eq": "I₁ = 100 MW ÷ 20 kV = 5000 A"
  },
  {
   "at": "s3",
   "eq": "I₂ = 100 MW ÷ 240 kV ≈ 417 A"
  }
 ],
 "answer": "1 : 12;  5000 A → 417 A",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 39",
 "check": "12× less current → 144× less I²R heat in the line"
};
