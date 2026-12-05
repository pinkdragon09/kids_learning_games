# Meteorology: Storm Spotter Academy

A severe-weather training game for Division B Meteorology (2027 topic: severe
weather and storms). Its 22 missions cover station models and METAR codes,
radar, soundings, forecast models, clouds, heat and drought, hail and floods,
lightning, tornadoes, hurricanes, winter storms, NWS watches and warnings,
historic storms, and recent case files. Each mission lists the 2027 rule
section it practices. Questions with numbers are randomized each round, and XP,
streaks and badges are saved in the browser. Two players can keep separate
progress on the same device.

**Play online:** [Storm Spotter Academy](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/meteorology/).

**Play a downloaded copy:** open [`index.html`](index.html) in Chrome. No install
or server needed.

**Edit the game:** missions are in the `index.html` script. Each mission has an
`id`, `title`, `rule`, `blurb`, short lessons, and a `qs` list of questions.
Fixed questions use `Q(...)` and randomized ones are generator functions such
as `gBlizzard`. Player names are in `PLAYERS`.

All questions are original practice material.
