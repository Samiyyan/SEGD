# SEGD

<img src="logo.png" alt="SEGD logo" width="180">

**SUPER EASY GAME DEVELOPMENT**

SEGD is a beginner-friendly programming language for creating 2D HTML5 games. Write a `.segd` file, run it in a browser, and export one folder that can be hosted anywhere.

## Quick start

### Development install

```bash
python -m pip install -e .
segd new my-game
segd run my-game/main.segd
```

### PyPI install

The PyPI release is not published yet. After it is released, install it with:

```bash
python -m pip install segd-lang
```

The installed command remains `segd`.

## Example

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
segd new my-game
segd check my-game/main.segd
segd run my-game/main.segd
segd build my-game/main.segd -o build/my-game
segd version
segd help
```

On Windows, use `py -m pip install -e .` and the same `segd` commands.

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

## Project layout

- `segd/compiler` - lexer, parser, AST, semantic analysis, and code generator
- `segd/runtime` - browser Canvas runtime and HTML5 exporter
- `docs` - static documentation website
- `examples` - compilable example games
- `tests` - automated compiler and export tests

## License and project rights

SEGD is open-source software released under the standard [MIT License](LICENSE).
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
