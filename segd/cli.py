import argparse
import http.server
import socketserver
import shutil
import subprocess
import tempfile
import webbrowser
from pathlib import Path

from .compiler.compiler import Generator, compile_file, compile_module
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

GENERAL_STARTER = '''function greet(name: text) -> text
  return "Hello, " + name

const message = greet("world")
print(message)
'''


def create_project(path: str, template: str = "general") -> Path:
    project = Path(path)
    project.mkdir(parents=True, exist_ok=False)
    (project / "assets").mkdir()
    source = STARTER if template == "game" else GENERAL_STARTER
    (project / "main.segd").write_text(source, encoding="utf-8")
    print(f"Created SEGD project: {project}")
    if template == "game":
        print("Next: segd run main.segd")
    else:
        print("Next: segd run main.segd (requires Node.js 18 or later)")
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
        source = file.read_text(encoding="utf-8")
        program = Parser(source, str(file)).parse()
        SemanticAnalyzer(str(file)).analyze(program)
        if not Generator(program).game_mode:
            node = shutil.which("node")
            if not node:
                print("Running general SEGD programs requires Node.js 18 or later. Install Node.js, then try again.")
                return 1
            with tempfile.TemporaryDirectory(prefix="segd-run-") as temp_dir:
                module = Path(temp_dir) / file.with_suffix(".mjs").name
                compile_module(file, module)
                return subprocess.run([node, str(module)], check=False).returncode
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
        source = file.read_text(encoding="utf-8")
        program = Parser(source, str(file)).parse()
        SemanticAnalyzer(str(file)).analyze(program)
        if not Generator(program).game_mode:
            target = Path(output) if output else Path("build") / file.with_suffix(".mjs").name
            if target.suffix != ".mjs":
                target = target / file.with_suffix(".mjs").name
            result = compile_module(file, target)
            print(f"Built SEGD module: {result}")
            return 0
        result = compile_file(file, output)
        print(f"Built HTML5 game: {result / 'index.html'}")
        return 0
    except SEGDCompileError as error:
        print(error)
        return 1


def compile_program(path: str, output: str | None = None) -> int:
    file = Path(path)
    if not file.is_file():
        print(f"Could not find {file}")
        return 1
    try:
        target = Path(output) if output else file.with_suffix(".mjs")
        if target.is_dir():
            target = target / file.with_suffix(".mjs").name
        if target.suffix != ".mjs":
            target = target.with_suffix(".mjs")
        result = compile_module(file, target)
        print(f"Compiled SEGD module: {result}")
        return 0
    except SEGDCompileError as error:
        print(error)
        return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="segd", description="SEGD - Software Engine for General Development")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="Create a new SEGD project")
    new.add_argument("path")
    new.add_argument("--template", choices=("general", "game"), default="general")

    run = sub.add_parser("run", help="Run a game in the browser or a program with Node.js")
    run.add_argument("file")
    run.add_argument("--port", type=int, default=8080)

    build = sub.add_parser("build", help="Build an HTML5 game or JavaScript module")
    build.add_argument("file")
    build.add_argument("-o", "--output")

    compile_cmd = sub.add_parser("compile", help="Compile a general-purpose SEGD program to a JavaScript module")
    compile_cmd.add_argument("file")
    compile_cmd.add_argument("-o", "--output")

    check = sub.add_parser("check", help="Check SEGD syntax")
    check.add_argument("file")

    sub.add_parser("version", help="Show SEGD version")
    sub.add_parser("help", help="Show this help")

    args = parser.parse_args(argv)
    if args.command == "new":
        create_project(args.path, args.template)
        return 0
    if args.command == "run":
        return run_game(args.file, args.port)
    if args.command == "build":
        return build_game(args.file, args.output)
    if args.command == "compile":
        return compile_program(args.file, args.output)
    if args.command == "check":
        return check_file(args.file)
    if args.command == "version":
        print("SEGD 0.2.0 - Software Engine for General Development")
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
