# SEGD Language Specification

Copyright (c) 2026 Samiyyan Alam Mridha.
SEGD — Super Easy Game Development — is released under the [MIT License](LICENSE).
The MIT License does not grant trademark or brand rights in the SEGD name or logo.

SEGD (Super Easy Game Development) is a line-oriented language for 2D HTML5 games. It is implemented as a real lexer, parser, semantic analyzer, code generator, and browser runtime.

## Design goals

- Natural English commands
- One operation per line
- Indentation for blocks instead of brackets
- No semicolons or required punctuation
- Familiar, consistent words: `make`, `set`, `move`, `if`, `on`, `play`
- Beginner-readable compiler errors

## Project settings

```segd
game title "My Game"
game width 960
game height 540
game fps 60
game background "#1b1f2a"
```

## Variables

```segd
set score to 0
set speed to 5
set alive to true
set name to "Explorer"
add 10
subtract 2
```

## Objects

```segd
make player hero at 100 100 size 40 40 color "#58a6ff"
make enemy monster at 700 300 size 50 50 image "monster.png"
make item coin at 500 200 size 25 25 color "#ffd700"
```

Object kinds include `player`, `enemy`, `item`, or `object`.

## Commands

```segd
move hero left 5
jump hero force 500
delete coin
show hero
hide hero
set hero speed to 220
set hero gravity to 900
set hero x to 100
set hero y to 200
display "Hello!" at 20 40
say "Ready" at 20 80
play sound "jump.wav"
play music "level.wav"
stop music
volume 0.5
pause
resume
restart
end game
```

## Events

```segd
on start
  set score to 0

on update
  if key left is down
    move hero left 5

on key space
  jump hero force 500

on collision hero coin
  add 10
  delete coin

every 1 seconds
  set timer to true
```

The `on mouse down`, `on key ...`, `on start`, `on update`, and `on collision` forms are supported.

## Conditions

```segd
if score > 10
if score >= 100
if score is equal to 50
if hero touches coin
if key left is down
if mouse is down
```

Comparison operators are `>`, `<`, `>=`, `<=`, `=`, `==`, `is`, and `is not`.

## Repetition

```segd
repeat 10 times
  add 1

while score < 100
  add 1

forever
  add 1
```

Forever and repeat blocks execute in the browser runtime. Comments begin with `#`.

## HTML5 export

`segd build main.segd -o build` creates `index.html`, `runtime.js`, `game.js`, and an `assets` folder. The export uses Canvas and Web Audio; it does not require Python in the browser.

## Implementation status

The first release implements line-oriented parsing, semantic object checks, variables, Canvas objects, keyboard input, mouse input, collisions, text, image and sound hooks, game settings, timers/events, score, health, and HTML5 export. Some advanced animation, touch gestures, networking, and complex expression features remain planned.
