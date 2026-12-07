window.LESSON = {
 "title": "Heat Steel Until It Grows: Chaining Three Formulas",
 "tag": "CIRCUIT LAB  ·  CHALLENGE 17  ·  STEP BY STEP",
 "scenes": [
  {
   "section": "CHALLENGE 17",
   "items": [
    {
     "at": "hook",
     "text": "Expansion → heat → power → time",
     "kind": "good"
    }
   ],
   "from": "hook"
  },
  {
   "section": "THE IDEA",
   "head": "Three links",
   "items": [
    {
     "at": "idea1",
     "text": "Expansion: ΔL/L = αΔT,   ΔV/V = 3αΔT"
    },
    {
     "at": "idea2",
     "text": "Heat: Q = m c ΔT"
    },
    {
     "at": "idea3",
     "text": "Power: P = V²/R,  useful P = efficiency × P"
    }
   ],
   "from": "idea1"
  },
  {
   "section": "WORKED SOLUTION",
   "items": [
    {
     "at": "q",
     "text": "10 cm³ steel (7.85 g/cm³, c = 0.47, α = 12×10⁻⁶) · 20 V, 4 Ω, 75% · grow 0.9%",
     "kind": "note"
    },
    {
     "at": "plan",
     "text": "Plan: ΔT → Q → t",
     "kind": "good"
    },
    {
     "at": "s1",
     "text": "ΔT = 0.009 ÷ (3 × 12×10⁻⁶) = 250 °C"
    },
    {
     "at": "s2",
     "text": "m = 10 × 7.85 = 78.5 g"
    },
    {
     "at": "s3",
     "text": "Q = 78.5 × 0.47 × 250 ≈ 9224 J"
    },
    {
     "at": "s4",
     "text": "P = 0.75 × 20² ÷ 4 = 75 W"
    },
    {
     "at": "s5",
     "text": "t = 9224 ÷ 75 ≈ 123 s",
     "kind": "answer"
    }
   ],
   "from": "q"
  },
  {
   "section": "WHY IT WORKS",
   "items": [
    {
     "at": "why1",
     "text": "(1 + αΔT)³ ≈ 1 + 3αΔT  (α is tiny)",
     "kind": "bullet"
    },
    {
     "at": "why2",
     "text": "Efficiency: the rest of the energy leaks into the air",
     "kind": "bullet"
    }
   ],
   "from": "why1"
  },
  {
   "section": "COMMON MISTAKE",
   "items": [
    {
     "at": "m1",
     "text": "✗ α instead of 3α for volume → ΔT three times too big",
     "kind": "warn"
    },
    {
     "at": "m2",
     "text": "✗ Forgetting efficiency (useful P < total P)",
     "kind": "warn"
    }
   ],
   "from": "m1"
  },
  {
   "section": "YOUR TURN",
   "pause": true,
   "items": [
    {
     "at": "try",
     "text": "20 cm³ steel, 12 V, 2 Ω heater, 80%. Grow 0.36%. Time?",
     "kind": "bullet"
    },
    {
     "at": "ans1",
     "text": "ΔT = 100 °C,  m = 157 g,  Q ≈ 7380 J"
    },
    {
     "at": "ans2",
     "text": "P = 0.8 × 72 = 57.6 W → t ≈ 128 s",
     "kind": "answer"
    }
   ],
   "from": "try"
  },
  {
   "section": "RECAP",
   "items": [
    {
     "at": "recap",
     "text": "Expansion → temperature → heat → time",
     "kind": "good"
    }
   ],
   "from": "recap"
  },
  {
   "items": [],
   "from": "cta"
  }
 ]
};
