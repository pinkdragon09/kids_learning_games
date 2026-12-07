window.PROBLEM = {
 "title": "Half the Voltage, How Much Power?",
 "text": [
  "A heater is rated 1500 W at 120 V.",
  "It is plugged into 60 V instead.",
  "Assuming its resistance stays the same, what power does it use?"
 ],
 "plan": "rated values → R → P = V²/R",
 "diagram": null,
 "steps": [
  {
   "at": "s1",
   "eq": "R = 120² ÷ 1500 = 9.6 Ω"
  },
  {
   "at": "s2",
   "eq": "P = 60² ÷ 9.6"
  }
 ],
 "answer": "P = 375 W",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 40",
 "check": "Half the voltage → ¼ the power (P ∝ V²)"
};
