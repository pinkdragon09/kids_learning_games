# Heredity: Gene Lab

An animated genetics tutorial for the 2027 Division B Heredity event. It has
23 lessons covering every rule topic, from Mendel's laws to Sanger sequencing.
A level picker shows the 16 Regional lessons, plus the extra State (6) and
Nationals (1) lessons.

Each lesson has:

- **See it step by step:** an animated diagram for each step (93 in all), with
  Back, Next and Play all. Every step ends with a "Pause and predict" question
  and a reasoning reveal.
- **Key ideas and a worked example.**
- **Practice:** three questions with explanations. Progress is saved in the
  browser.

## Labs

Seven hands-on labs, found inside the matching lessons and under **All labs**:

| Lab | What you do |
|---|---|
| Punnett square builder | Pick one- or two-gene parents and watch gametes fill the square, with genotype and phenotype ratios |
| Mitosis & meiosis player | Step through each stage as chromosomes move. Shows crossing over and lets you flip a pair at metaphase I (independent assortment) |
| DNA pairing & replication | Build the antiparallel partner strand, then watch a replication fork make the leading and lagging strands |
| Gene → protein decoder | Transcribe and translate a gene, then mutate bases to see silent, missense, nonsense and frameshift mutations |
| Hardy–Weinberg explorer | Slide p and watch p², 2pq and q² across 100 individuals |
| Genetic drift simulator | Run six populations of different sizes, with an optional bottleneck |
| PCR thermocycler | Watch denature, anneal and extend steps, and the copy count double each cycle |

**Play online:** [Gene Lab](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/heredity/).

**Play a downloaded copy:** open [`index.html`](index.html) in Chrome. No install
or server needed.

## Editing

Everything is in `index.html`:

- `LESSONS` (one long line near the top of the script) holds each lesson's
  `intro`, `points`, `example`, step-by-step `guide` and the three `questions`.
  In each question, `answer` is the index of the correct option.
- `diagram(l, s, w)` draws the picture for lesson `l`, step `s`.
- `LABS.<name>` contains each lab.

All lessons, questions and diagrams are original practice material.
