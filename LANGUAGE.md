# SEGD Language Specification

Copyright (c) 2026 Samiyyan Alam Mridha.

**SEGD** means **Software Engine for General Development**. Its slogan is **One
Language. Everything.** SEGD keeps the `.segd` extension and aims to be a
readable language for building software across platforms.

The current compiler translates a supported SEGD subset to JavaScript ES
modules. This is a working foundation, not a claim that all planned targets or
libraries already exist.

## Design

- One instruction per line; no semicolons are needed.
- Indentation marks the contents of functions and control-flow blocks.
- English-like words make common operations easy to scan.
- `let`, `const`, arithmetic symbols, and familiar function calls make
  expressions precise without replacing the language's readable style.
- The compiler reports source file and line for syntax and supported type errors.

## Variables and values

Values currently include numbers, text, booleans, `null`, and lists.
Types are inferred where possible; optional annotations are `number`, `text`,
`boolean`, and `list`.

```segd
let score: number = 0
const player_name: text = "Ari"
let is_ready: boolean = true
let colors: list = ["blue", "green", "gold"]
set score = score + 10
print(player_name)
```

The built-in `std` library currently provides `print`, `text`, `number`,
`length`, `abs`, `floor`, `ceil`, `round`, `min`, `max`, `clamp`, `random`,
and asynchronous `wait(milliseconds)`.

```segd
print(std.clamp(score, 0, 100))
await std.wait(250)
```

`let` declares a variable that can be reassigned. `const` declares a binding
that cannot be reassigned. The compiler checks simple incompatible literal
annotations; full static type inference is not implemented.

## Expressions and conditions

Numbers, quoted text, booleans, `null`, lists, parentheses, property access,
function calls, and these operators are supported:

```segd
let total = (price * count) + tax
if total >= 100
  print("Large order")
else
  print("Small order")
```

Operators include `+`, `-`, `*`, `/`, `%`, `**`, comparisons, `==`, `!=`,
`and`/`&&`, and `or`/`||`.

## Functions and loops

```segd
function add(left: number, right: number) -> number
  return left + right

let result = add(4, 5)

for color in colors
  print(color)

while score < 100
  set score = score + 1
```

Parameter and return annotations are accepted as documentation in the current
release; only simple literal type mismatches are checked.

## Classes

```segd
class Counter
  let value: number = 0

  function increase()
    set this.value = this.value + 1

  function read() -> number
    return this.value

let counter = new Counter()
counter.increase()
print(counter.read())
```

Classes compile to JavaScript classes and currently support fields and methods.
Inheritance, access modifiers, and static type checking of class members are
planned, not implemented.

## Modules

```segd
# math.segd
export function add(left: number, right: number) -> number
  return left + right
```

```segd
# main.segd
from "./math.segd" import add
print(add(2, 3))
```

`segd compile main.segd` compiles the entry file and its relative `.segd`
imports into `.mjs` modules. Imports must remain within the entry file's
project folder. Cyclic dependencies are emitted as JavaScript modules, but
have not received extensive compatibility testing.

## Errors and asynchronous functions

```segd
try
  throw "Something went wrong"
catch problem
  print(problem)

async function load_message()
  let response = await fetch("https://example.com/message")
  return await response.text()

let message = await load_message()
```

`try`, `catch`, and `throw` compile to JavaScript exception handling.
`async function` and `await` compile to JavaScript async operations. Running
general programs requires Node.js 18 or later; browser and server APIs depend
on the selected JavaScript environment.

## Game development compatibility

Existing game syntax remains available and compiles to the Canvas runtime:

```segd
game title "A Small Game"
game width 800
game height 600
make player hero at 100 100 size 40 40 color "#58a6ff"

on update
  if key right is down
    move hero right 5
```

Game programs continue to use `segd run file.segd` in a browser and
`segd build file.segd` to export HTML5.

## CLI workflow

```console
segd new my-project
segd check my-project/main.segd
segd compile my-project/main.segd -o build/main.mjs
segd run my-project/main.segd
```

The general-purpose target is JavaScript ES modules. Dedicated native desktop,
mobile, database, IDE, and other platform toolchains are future work.

## Current implementation status

**Implemented:** lexer/parser/AST, JavaScript code generation, variables,
expressions, simple annotations, functions, classes, imports/exports, `if`,
`for`, `while`, `try`/`catch`/`throw`, async functions, `await`, Node execution,
the small built-in `std` library, and existing HTML5 game compilation/export.

**Not yet implemented:** native type system, broader standard library, package
manager, module versioning, HTTP server or database frameworks, frontend
component framework, native desktop/mobile output, IDE development framework,
and language server. Do not treat these as supported SEGD features.
