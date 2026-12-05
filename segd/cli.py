import argparse
import http.server
import socketserver
import sys
import webbrowser
from pathlib import Path

from .compiler.compiler import compile_file
from .compiler.errors import SEGDCompileError
from .compiler.parser import Parser
from .compiler.semantic import SemanticAnalyzer


STARTER = '''game title "My SEGD Game"
game width 960
game height 540
game fps 60
game background "#1b1f2a"

set score to 0
make player hero at 100 100 size 40 40 color "#58a6ff"

on start
  say "Use arrow keys!" at 20 40

on update
  if key left is down
    move hero left 4
  if key right is down
    move hero right 4
'''


def create_project(path: str) -> Path:
    project = Path(path)
    project.mkdir(parents=True, exist_ok=False)
    (project / "assets").mkdir()
    (project / "main.segd").write_text(STARTER, encoding="utf-8")
    print(f"Created SEGD project: {project}")
    print("Next: segd run main.segd")
    return project


def check_file(path: str) -> int:
    file = Path(path)
    if not file.is_file():
        print(f"Could not find {file}")
        return 1
    try:
        source = file.read_text(encoding="utf-8")
        program = Parser(source, str(file)).parse()
        SemanticAnalyzer(str(file)).analyze(program)
        print(f"OK: {file}")
        return 0
    except SEGDCompileError as error:
        print(error)
        return 1


def run_game(path: str, port: int = 8080) -> int:
    file = Path(path)
    if not file.is_file():
        print(f"Could not find {file}")
        return 1
    try:
        output = compile_file(file)
    except SEGDCompileError as error:
        print(error)
        return 1
    handler = lambda *args, **kwargs: http.server.SimpleHTTPRequestHandler(*args, directory=str(output), **kwargs)
    with socketserver.TCPServer(("", port), handler) as server:
        url = f"http://127.0.0.1:{port}"
        print(f"SEGD game running at {url}")
        print("Press Ctrl+C to stop.")
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")
    return 0


def build_game(path: str, output: str | None = None) -> int:
    file = Path(path)
    if not file.is_file():
        print(f"Could not find {file}")
        return 1
    try:
        result = compile_file(file, output)
        print(f"Built HTML5 game: {result / 'index.html'}")
        return 0
    except SEGDCompileError as error:
        print(error)
        return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="segd", description="SEGD - Super Easy Game Development")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="Create a new game project")
    new.add_argument("path")

    run = sub.add_parser("run", help="Run a game in the browser")
    run.add_argument("file")
    run.add_argument("--port", type=int, default=8080)

    build = sub.add_parser("build", help="Export a playable HTML5 game")
    build.add_argument("file")
    build.add_argument("-o", "--output")

    check = sub.add_parser("check", help="Check SEGD syntax")
    check.add_argument("file")

    sub.add_parser("version", help="Show SEGD version")
    sub.add_parser("help", help="Show this help")

    args = parser.parse_args(argv)
    if args.command == "new":
        create_project(args.path)
        return 0
    if args.command == "run":
        return run_game(args.file, args.port)
    if args.command == "build":
        return build_game(args.file, args.output)
    if args.command == "check":
        return check_file(args.file)
    if args.command == "version":
        print("SEGD 0.1.0")
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
