# Anatomy & Physiology: Body Lab

An animated tutorial for the 2027 Division B Anatomy & Physiology event, which
covers the respiratory, digestive and immune systems. It has 27 lessons covering
every rule topic, including treatments and prevention. A level picker shows the
20 Regional lessons, or all 27 for State & Nationals.

Each lesson has:

- **See it step by step:** an animated diagram for each step (89 in all),
  with Back, Next and Play all. Every step ends with a "Pause and predict"
  question and a reasoning reveal.
- **Key ideas and a worked example.**
- **Practice:** three questions with explanations (81 in all). Progress is
  saved in the browser.

## Labs

Seven hands-on labs, found inside the matching lessons and under **All labs**:

| Lab | What you do |
|---|---|
| Breathing pump | Change rate, depth and dead space; watch the chest and a live volume trace; see minute and alveolar ventilation |
| Spirogram reader | Compare healthy, obstructive and restrictive patients, or diagnose a mystery patient |
| Oxygen dissociation curve | Change pH, temperature, 2,3-BPG or switch to fetal hemoglobin and watch the curve shift and O₂ unloading change |
| Digestion journey | Follow a bite of food stop by stop, with mechanical and chemical digestion, absorption, and nutrient progress bars |
| Gut wall explorer | Click the four layers of the wall and compare the lining of each region |
| Immune response timeline | Run a first infection, then the same germ again, and watch innate, IgM and IgG responses |
| Hypersensitivity sorter | Sort 12 conditions into types I–IV |

**Play online:** [Body Lab](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/anatomy-and-physiology/).

**Play a downloaded copy:** open [`index.html`](index.html) in Chrome. No install
or server needed.

## Editing

Everything is in `index.html`:

- `LESSONS` near the top of the script lists each lesson's `intro`, `points`,
  `example`, step-by-step `guide` and three `questions`. Each guide step's `fig`
  names the diagram to draw, such as `{s:"gi",hl:"stomach"}`.
- `scene()` and the `sc…` functions draw the diagrams.
- `LABS.<name>` contains each lab.

All lessons, questions and diagrams are original practice material. They are for
learning, not medical advice.
