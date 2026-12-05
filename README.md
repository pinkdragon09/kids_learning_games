# Kids Learning Games

A collection of free learning games that run in the browser, grouped by
subject. Each game is a single HTML file: no install, no server, no sign-up.

**Play online:** [pinkdragon09.github.io/kids_learning_games](https://pinkdragon09.github.io/kids_learning_games/)
lists every game.

## What's here

| Subject | Game | Status | Play | Folder |
|---|---|---|---|---|
| Math | Algebra Arcade (Set 2, with story endings) | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/) | [`math/algebra-arcade`](math/algebra-arcade) |
| Math | Algebra Arcade (Set 1) | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/set-1.html) | [`math/algebra-arcade`](math/algebra-arcade) |
| English | Grammar Detective (grade 6) | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/english/grammar-detective/) | [`english/grammar-detective`](english/grammar-detective) |
| Science Olympiad | Meteorology: Storm Spotter Academy | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/meteorology/) | [`science-olympiad/meteorology`](science-olympiad/meteorology) |
| Science Olympiad | Heredity: Gene Lab (genetics) | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/heredity/) | [`science-olympiad/heredity`](science-olympiad/heredity) |
| Science Olympiad | Anatomy & Physiology: Body Lab | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/anatomy-and-physiology/) | [`science-olympiad/anatomy-and-physiology`](science-olympiad/anatomy-and-physiology) |
| Science Olympiad | Circuit Lab: Logic Lab (digital logic) | ✅ Ready | [Play](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/circuit-lab/logic-lab.html) | [`science-olympiad/circuit-lab`](science-olympiad/circuit-lab) |
| Science Olympiad | Circuit Lab Shorts (5 videos) | ✅ Ready | [Watch](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/circuit-lab/shorts/) | [`science-olympiad/circuit-lab/shorts`](science-olympiad/circuit-lab/shorts) |
| Science Olympiad | Circuit Lab: more tutorials | 🚧 Planned | | [`science-olympiad/circuit-lab`](science-olympiad/circuit-lab) |

Each folder has its own README with what the game covers and how to edit it.

![Player1’s Algebra Arcade story ending](math/algebra-arcade/images/algebra-story-ending-preview.jpg)

## Folder layout

```
index.html                  Home page listing every game
math/
  algebra-arcade/           Player1’s Algebra Arcade (index.html = Set 2, set-1.html)
    images/                 Screenshots
    source/                 Editable source files for the algebra game
english/
  grammar-detective/        Grammar Detective
science-olympiad/           Science Olympiad Division B, 2027 events
  meteorology/              Storm Spotter Academy
  heredity/                 Gene Lab
  anatomy-and-physiology/   Body Lab
  circuit-lab/              Logic Lab (logic-lab.html), shorts/ (videos)
```

The `Storm-Spotter-Academy.html` file at the top level only redirects to the
game's new location, so older links keep working.

## Play a downloaded copy

Download the repository and open `index.html`, or any game's `index.html`, in
Chrome.

## Saved progress

Each game saves progress in the browser and device it's played on. The website
and a downloaded copy keep separate progress. Progress saved on the website
before the games moved into folders is still there, because the site address
is the same.

## Adding a new game

1. Put the game in the folder for its subject, e.g.
   `science-olympiad/heredity/index.html`. Start a new subject folder if none
   fits.
2. Add a README.md in that folder covering topics, how to play, and how to edit
   the questions.
3. Add a card to the top-level `index.html` (or switch a "coming soon" card to
   a link), and add a row to the table above.
4. Only publish original material. Past competition tests, answer keys, rules
   manuals and other people's slides stay out of this public repo, but you can
   link to their public sources.
