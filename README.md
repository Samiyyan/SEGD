# SEGD

<img src="logo.png" alt="SEGD logo" width="180">

**Software Engine for General Development**

**One Language. Everything.**

SEGD is an easy-to-read programming language with the `.segd` extension. The
current release has a general-purpose compiler that translates supported
programs to JavaScript modules, plus the original Canvas game runtime and HTML5
export workflow. Websites, backend frameworks, databases, native mobile and
desktop targets are future directions—not features this release claims to
provide.

The current general-purpose foundation includes variables, expressions,
functions, classes, modules, control flow, errors, async/await, and a small
`std` library. Read [LANGUAGE.md](LANGUAGE.md) for precise support and limits.

## Quick start

### Development install

```bash
python -m pip install -e .
segd new hello
segd run hello/main.segd
```

### Install from PyPI

The package name is `segd-lang`. Install it from PyPI once a release is
published:

```bash
python -m pip install segd-lang
```

The installed command is `segd`.

## Example

General-purpose SEGD:

```segd
function greet(name: text) -> text
  return "Hello, " + name

const message = greet("world")
print(message)
```

Existing game syntax remains supported with the game template:

```segd
game title "My First Game"
game width 960
game height 540

make player hero at 100 100 size 40 40 color "#58a6ff"
set score to 0

on start
  say "Use arrow keys!" at 20 40

on update
  if key left is down
    move hero left 5
  if key right is down
    move hero right 5
```

## Commands

```bash
segd new hello
segd check hello/main.segd
segd compile hello/main.segd -o build/main.mjs
segd run hello/main.segd
segd new my-game --template game
segd run my-game/main.segd
segd build my-game/main.segd -o build/my-game
segd version
segd help
```

General-purpose programs compile to JavaScript ES modules. `segd run` requires
Node.js 18 or later for those programs. Game programs keep browser-run and HTML5
export behavior. On Windows, use `py -m pip install -e .` for development or
`py -m pip install segd-lang` after a PyPI release exists.

## Documentation

Open [docs/index.html](docs/index.html) locally. The language specification is in [LANGUAGE.md](LANGUAGE.md).

## Visual Studio Code support

The repository includes a VS Code extension in [vscode-segd/](/workspaces/SEGD/vscode-segd).
It provides `.segd` file recognition, an SEGD file icon, real TextMate syntax coloring,
snippets, command completion suggestions, and hover examples.

## Examples

- [Snake](examples/snake/main.segd)
- [Platformer](examples/platformer/main.segd)
- [Shooting](examples/shooter/main.segd)
- [Collecting](examples/collecting/main.segd)
- [Pong](examples/pong/main.segd)
- [General-purpose language example](examples/general/main.segd)
- [Async/await example](examples/general/async.segd)

## Project layout

- `segd/compiler` - lexer, parser, AST, semantic analysis, and code generator
- `segd/runtime` - browser Canvas runtime and HTML5 exporter
- `docs` - static documentation website
- `examples` - compilable example games
- `tests` - automated compiler and export tests

## License and project rights

SEGD (Software Engine for General Development) is open-source software released
under the standard [MIT License](LICENSE).
The copyright notice in that file identifies **Samiyyan Alam Mridha** as the copyright holder.
Copyright ownership of individual contributions remains with their respective authors subject to the repository license.

The MIT License covers the SEGD source and documentation to the extent supplied with the project.
It does **not** automatically grant ownership or a trademark license for the SEGD project name, brand name, or logo.
Those rights are not transferred merely by using or redistributing the software.
See [LICENSE_GUIDE.md](LICENSE_GUIDE.md) for distribution, notice, and compliance guidance.
Third-party components are identified in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Contributing

Contributions are welcome under the terms of the MIT License.
Before submitting a change, read [CONTRIBUTING.md](CONTRIBUTING.md).
Do not submit licensed material unless you have the right to contribute it and can document its license.
