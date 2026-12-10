# Anatomy & Physiology 2027 Div B: problem-solving series (design)

Year 3 of the rotation: **Respiratory, Digestive, Immune**, plus their major disorders.

Sources:
- Alice's 2027 SO/Anatomy folder:
  - `1-27 A&P-YR3.pptx` (73-slide training deck)
  - `Cheatsheet_A (1).docx`
  - `SO_Division_B_Anatomy_2027_Mouth_and_Tongue….docx` (two-sided sheet)
- The two-sided sheet's header sets the level split: "State/National only: ★ topics and
  all treatments/prevention". So unstarred topics are **Regional (R)**, and ★ topics and
  any treatment or prevention are **State & National (S)**. Regional videos name a disorder
  and its clues but leave out treatments.

## Format (same as Circuit Lab)

| Piece | Circuit Lab | Anatomy |
|---|---|---|
| Landscape tutorial, 1920×1080, about 2 min, 6 chapters | `clcx-NN` | `apx-NN` (continues after apx-01 to apx-10) |
| Matching Short, 1080×1920, about 45 s, same problem | `clc-NN` | `aps-NN` (same NN as its tutorial) |
| Generator | `make_clc_long.py`, `make_clc.py` | new `tools/make_apx2.py` (don't touch the peer's make_hdx*/make_mtx2) |

- **Tutorial lines:** hook, hook_2, q, strat, k1 to k3, s1 to s7, why, m1, m2, try, pause
  (5 s), ans1 to ans2, recap, cta.
  - Chapters: The challenge / Key concepts / Worked solution / Common mistakes /
    Your turn / Recap.
- **Short lines:** hook, plan, s1 to s4, pause (4 s), answer, cta.
  - Banner: "Can you solve it?" (or "Can you figure it out?"), plus a custom thumbnail
    from `make_thumb.py`.
- **Narration:** Helen voice clone. Each line is 25 words or fewer, numbers spelled out,
  no symbols. Say "C D four", "I g E", "P O two".
- **youtube.json:**
  - "Anatomy & Physiology" in the first description line, so `levels_2027.label()` picks the event.
  - Body Lab link: `science-olympiad/anatomy-and-physiology/`.
  - The Helen line, and `containsSyntheticMedia: true`.
- **Levels:** add `apx-11` to `apx-25` and `aps-11` to `aps-25` to `PREFIX_LEVELS`
  (R, with S as marked below).
- **Playlist:** "Anatomy & Physiology Challenge · SciOly 2027 Div B Practice Problems" (created
  Dec 9, 2026, Public). The older "Anatomy & Physiology · SciOly 2027 Div B" playlist stays for lessons.

## The 15 problems

| NN | Level | Title (tutorial; the Short uses the part before the colon) | The challenge, worked solution | Your turn (pause) |
|---|---|---|---|---|
| **Respiratory** | | | | |
| 11 | R | Lung Volume Puzzle: Find FRC, VC and TLC | TV 500, IRV 3000, ERV 1100, RV 1200 mL. IC = 3500, FRC = 2300, VC = 4600, TLC = 5800. Twist: a spirometer can't measure RV, FRC or TLC | VC 4800, TV 500, IRV 3100: find ERV (1200). With RV 1200, find TLC (6000) |
| 12 | R | Where Did the Peanut Go? Follow the Airway | Put the route in order: nose → pharynx → larynx → trachea → bronchi → bronchioles → alveoli. An inhaled peanut usually lodges in the **right** main bronchus (wider, shorter, more vertical) | Which lung has 3 lobes, and why does the left have only 2? (Right lung; the heart takes up room on the left) |
| 13 | R | Breathing Pattern Detective | Five patients, each with rate, depth and CO₂: eupnea, tachypnea, hyperpnea (deeper breathing that matches demand, CO₂ normal), hyperventilation (CO₂ low), apnea. The key clue is CO₂ compared with demand | A nervous student breathes fast with tingling fingers and low CO₂: hyperventilation |
| 14 | R | Climb a Mountain: Why Thin Air Makes You Pant | O₂ is 21% at every altitude. 0.21 × 760 ≈ 160 mmHg at sea level; 0.21 × 380 ≈ 80 mmHg high up, so PO₂ is halved. Chain: low PO₂ → breathe more → CO₂ falls → alkalosis → kidneys excrete bicarbonate (days) → EPO → more red cells (weeks) | Put four altitude responses in order, from minutes to weeks |
| 15 | **S ★** | The Breath-Hold Trap: CO₂, Not O₂, Makes You Breathe | CO₂ rises → CSF pH falls → central chemoreceptors in the medulla → urge to breathe; the pons adjusts the rhythm. A swimmer who hyperventilates first lowers CO₂, so O₂ can run out before the urge comes (blackout danger) | Which drives breathing more strongly, low O₂ or high CO₂? Predict what holding your breath does to blood pH (it falls) |
| **Digestive** | | | | |
| 16 | R | Count the Teeth: Adult vs Child | Per quarter of the mouth: 2 incisors, 1 canine, 2 premolars, 3 molars = 8, × 4 = 32 (8 / 4 / 8 / 12, as in the deck). Their jobs: incisors cut, canines tear, premolars and molars grind | Wisdom teeth removed: 28. A child's set has no premolars and 2 molars per quarter: 20 |
| 17 | R | Why Villi Matter: Multiply the Surface | Textbook model: circular folds ×3, villi ×10, microvilli ×20 = ×600. Show it as multipliers only (absolute m² values in sources disagree, so don't quote one) | If villi flatten, how much area is lost? About ten times (link to absorption) |
| 18 | R | Name That Lining: Four Microscope Slides | Stratified squamous = esophagus (resists scraping). Gastric pits = stomach. Villi and microvilli = small intestine. Mucus crypts with no villi = colon (absorbs water). The four layers: mucosa, submucosa, muscularis, serosa | A slide with crypts and goblet cells but no villi: colon |
| 19 | R | Belly Map: Where Does Appendicitis Hurt? | Diagram facing you, so the patient's right is on **your left**. The ascending colon is on the patient's right; the route is hepatic flexure → transverse → splenic flexure → descending → sigmoid. Appendicitis pain starts near the navel and moves to the right lower quadrant | The pain is at your left lower corner of a facing diagram. Which side is that for the patient? (Right lower) |
| 20 | **S ★** | The Duodenum's Switchboard: Secretin and CCK | Acid → secretin → pancreatic bicarbonate. Fat or protein → CCK → pancreatic enzymes and gallbladder contraction. Bile route: hepatic ducts → common hepatic duct + cystic duct → common bile duct → duodenum | No gallbladder: the liver still makes bile, which trickles in all the time, so big fatty meals are harder to digest |
| **Immune** | | | | |
| 21 | R | Antibody Detective: Which Ig Is It? | Five clue cards. First made and activates complement = IgM. Crosses the placenta and most common in blood = IgG. In milk and mucus = IgA. Arms mast cells, allergy and parasites = IgE. B-cell receptor with IgM = IgD | A newborn's antibodies from mom: IgG across the placenta, then IgA in breast milk |
| 22 | R | Active or Passive? Four Ways to Be Immune | Natural active (catching chickenpox), artificial active (vaccine), natural passive (placenta or milk), artificial passive (immune globulin). Only active immunity makes memory | Immune globulin after a dog bite: artificial passive. Is it fast? Yes. Does it last? No |
| 23 | R | Hypersensitivity: Type I, II, III or IV? | Peanut hives in minutes = I (IgE, mast cells, histamine). Myasthenia gravis = II (antibody against a receptor). Serum sickness = III (immune complexes). Poison ivy after 48–72 h = IV (T cells). Classify only, no treatments | Nickel earring rash two days later: Type IV |
| 24 | R | HIV and the CD4 Countdown | CD4 helper T cells coordinate both responses. AIDS = CD4 under 200 per mm³ or a defining illness. Model: CD4 900, losing 50 a year untreated → reaches 200 in 14 years. Explain why opportunistic infections appear | Starts at 650, losing 75 a year: 6 years |
| 25 | **S ★** | Transplant Match: Graft Types and Rejection Clock | Autograft (self), isograft (identical twin), allograft (same species), xenograft (another species). Hyperacute = preformed antibodies, minutes to hours. Acute = T cells or antibodies, days to weeks. Chronic = narrowed vessels and fibrosis, months to years. Prevention: ABO/HLA match, crossmatch, immunosuppression | A pig heart valve: xenograft. A kidney failing within minutes of surgery: hyperacute rejection |

Totals: 12 Regional and 3 State & National. 5 respiratory, 5 digestive, 5 immune.
No overlap with apx-01 to apx-05 (spirogram patterns, minute/alveolar ventilation, O₂ curve,
digestive enzymes, primary/secondary response).

## Upload waves (daily upload cap is about 15)

- **Wave 1:** the 15 tutorials apx-11 to apx-25.
- **Wave 2 (next day):** the 15 Shorts aps-11 to aps-25. Each tutorial's cta points to its
  Short, so the Shorts go up the day after.
- Before publishing, add custom thumbnails to the Shorts (`make_thumb.py`, "Can you solve it?").

## Build order and QA (per batch of 5 pairs)

1. Write `script.json` for the tutorial and the Short. Check every fact against the deck
   and sheets; check levels against the ★ rule.
2. Run TTS **one at a time** (never in parallel), with the "Now," lead-in rule.
3. Read every line back with `check_asr.py`, then run timeline and render.
4. QA: voiceprint, loudness about -15 LUFS, chapters at least 11 s apart, no answer
   visible in pause frames, metadata OK.
5. Estimated time: about 30 min TTS per tutorial and 8 min per Short, so about 10 hours
   of TTS for all 30. Run it in three batches.
