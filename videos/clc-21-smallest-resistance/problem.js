window.PROBLEM = {
 "title": "Make the Smallest Resistance",
 "text": [
  "You have resistors of 2, 3, 4, 6 and 12 Ω.",
  "Using exactly three of them, what is the smallest",
  "equivalent resistance you can make?"
 ],
 "plan": "parallel shrinks R → pick the three smallest",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "Pick 2, 3, 4 Ω, all in parallel"
  },
  {
   "at": "s2",
   "eq": "1/R = ½ + ⅓ + ¼ = 13/12"
  },
  {
   "at": "s3",
   "eq": "R = 12/13 Ω"
  }
 ],
 "answer": "R = 12/13 ≈ 0.92 Ω",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 21",
 "check": "Largest? All series: 4 + 6 + 12 = 22 Ω"
};
