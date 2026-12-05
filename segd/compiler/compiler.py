import json
from pathlib import Path

from .parser import Parser, parse_value
from .semantic import SemanticAnalyzer
from .errors import SEGDCompileError
from . import ast
from .expressions import emit_expression


def js_value(value) -> str:
    if isinstance(value, str):
        return json.dumps(value)
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    return str(value)


def js_expr(text) -> str:
    if isinstance(text, str):
        return text
    return js_value(text)


def condition_js(words: list[str]) -> str:
    text = " ".join(words)
    if "key " in text and " is down" in text:
        key = text.split("key ", 1)[1].replace(" is down", "").strip()
        return f'runtime.keyDown("{key}")'
    if " touches " in text:
        left, right = text.split(" touches ", 1)
        return f'runtime.touches("{left.strip()}", "{right.strip()}")'
    replacements = {
        " is equal to ": " == ",
        " is not ": " != ",
        " is ": " == ",
        " and ": " && ",
        " or ": " || ",
        " true": " true",
        " false": " false",
    }
    out = text
    for a, b in replacements.items():
        out = out.replace(a, b)
    out = out.strip()
    if " touches " in out:
        left, right = out.split(" touches ", 1)
        return f'runtime.touches("{left.strip()}", "{right.strip()}")'
    if " key " in out and " is down" in out:
        key = out.split(" key ", 1)[1].replace(" is down", "").strip()
        return f'runtime.keyDown("{key}")'
    if " mouse is down" in out:
        return "runtime.mouseDown"
    if out.startswith("wall ") or out.startswith("wall at"):
        parts = out.split()
        direction = parts[-1] if len(parts) > 1 else "left"
        return f'runtime.wall("{direction}")'
    # plain variable comparisons and arithmetic
    import re
    out = re.sub(r"(?<![<>=!])=(?!=)", "==", out)
    out = re.sub(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", lambda m: m.group(1) if m.group(1) in ("true", "false", "and", "or") else f'runtime.vars["{m.group(1)}"]', out)
    return out


class Generator:
    def __init__(self, program: ast.Program):
        self.program = program
        self.config = {"title": "SEGD Game", "width": 960, "height": 540, "fps": 60, "background": "#1b1f2a"}
        self.lines: list[str] = []
        self.indent = 0
        self.class_depth = 0
        self.game_mode = any(
            isinstance(statement, (ast.GameConfig, ast.MakeObject, ast.MoveObject, ast.Event, ast.Display))
            for statement in self.program.statements
        )

    def emit(self, text: str = ""):
        self.lines.append("  " * self.indent + text)

    def generate(self) -> str:
        self.walk_block(self.program.statements)
        setup = "\n".join(self.lines)
        stdlib = (
            "const std = Object.freeze({\n"
            "  print: (...values) => console.log(...values),\n"
            "  text: (value) => String(value),\n"
            "  number: (value) => Number(value),\n"
            "  length: (value) => value == null ? 0 : (value.length ?? Object.keys(value).length),\n"
            "  abs: Math.abs, floor: Math.floor, ceil: Math.ceil, round: Math.round,\n"
            "  min: Math.min, max: Math.max,\n"
            "  clamp: (value, min, max) => Math.min(max, Math.max(min, value)),\n"
            "  random: (min = 0, max = 1) => Math.random() * (max - min) + min,\n"
            "  wait: (milliseconds) => new Promise(resolve => setTimeout(resolve, milliseconds))\n"
            "});"
        )
        if self.game_mode:
            config = json.dumps(self.config)
            return f"{stdlib}\nruntime.configure({config});\n{setup}"
        return f"{stdlib}\n{setup}"

    def walk_block(self, statements: list):
        for statement in statements:
            if isinstance(statement, ast.GameConfig):
                self.config[statement.key] = statement.value
            else:
                self.walk(statement)

    def walk(self, s):
        if isinstance(s, ast.SetVariable):
            if s.expr:
                expr = js_expr(s.value)
                expr = self.convert_expr(expr)
                self.emit(f'runtime.set("{s.name}", {expr});')
            else:
                self.emit(f'runtime.set("{s.name}", {js_value(s.value)});')
        elif isinstance(s, ast.VariableDeclaration):
            prefix = "export " if s.exported else ""
            keyword = "let" if s.mutable else "const"
            if self.class_depth:
                self.emit(f"{s.name} = {emit_expression(s.value)};")
            else:
                self.emit(f"{prefix}{keyword} {s.name} = {emit_expression(s.value)};")
        elif isinstance(s, ast.Assignment):
            self.emit(f"{s.name} = {emit_expression(s.value)};")
        elif isinstance(s, ast.FunctionDeclaration):
            prefix = "export " if s.exported else ""
            asynchronous = "async " if s.asynchronous else ""
            params = ", ".join(name for name, _ in s.parameters)
            signature = (
                f"{asynchronous}{s.name}({params}) {{"
                if self.class_depth
                else f"{prefix}{asynchronous}function {s.name}({params}) {{"
            )
            self.emit(signature)
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.ClassDeclaration):
            prefix = "export " if s.exported else ""
            self.emit(f"{prefix}class {s.name} {{")
            self.indent += 1
            self.class_depth += 1
            self.walk_block(s.body)
            self.class_depth -= 1
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.ReturnStatement):
            value = "" if s.value is None else " " + emit_expression(s.value)
            self.emit(f"return{value};")
        elif isinstance(s, ast.ExpressionStatement):
            self.emit(emit_expression(s.value) + ";")
        elif isinstance(s, ast.IfExpression):
            self.emit(f"if ({emit_expression(s.condition)}) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            if s.else_body:
                self.emit("} else {")
                self.indent += 1
                self.walk_block(s.else_body)
                self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.ForLoop):
            self.emit(f"for (const {s.name} of {emit_expression(s.iterable)}) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.WhileExpression):
            self.emit(f"while ({emit_expression(s.condition)}) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.TryCatch):
            self.emit("try {")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit(f"}} catch ({s.error_name}) {{")
            self.indent += 1
            self.walk_block(s.catch_body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.ThrowStatement):
            self.emit(f"throw {emit_expression(s.value)};")
        elif isinstance(s, ast.ImportStatement):
            path = s.path[:-5] + ".mjs" if s.path.endswith(".segd") else s.path
            if s.names:
                names = ", ".join(s.names)
                self.emit(f'import {{ {names} }} from {json.dumps(path)};')
            else:
                self.emit(f"import {json.dumps(path)};")
        elif isinstance(s, ast.MakeObject):
            args = {
                "x": s.x, "y": s.y, "width": s.width,
                "height": s.height, "kind": s.kind,
                "color": s.color, "image": s.image,
            }
            self.emit(f'runtime.make("{s.name}", {json.dumps(args)});')
        elif isinstance(s, ast.ObjectProperty):
            self.emit(f'runtime.objectProperty("{s.name}", "{s.property}", {js_value(s.value)});')
        elif isinstance(s, ast.DeleteObject):
            self.emit(f'runtime.delete("{s.name}");')
        elif isinstance(s, ast.Visibility):
            self.emit(f'runtime.visible("{s.name}", {str(s.visible).lower()});')
        elif isinstance(s, ast.MoveObject):
            amount = js_value(s.amount)
            if s.speed is not None:
                amount = js_value(s.speed)
            self.emit(f'runtime.move("{s.name}", "{s.direction}", {amount});')
        elif isinstance(s, ast.JumpObject):
            self.emit(f'runtime.jump("{s.name}", {js_value(s.force)});')
        elif isinstance(s, ast.Display):
            self.emit(f'runtime.display({js_value(s.text)}, {js_value(s.x)}, {js_value(s.y)}, {js_value(s.size)}, {js_value(s.color)});')
        elif isinstance(s, ast.PlaySound):
            self.emit(f'runtime.playSound({js_value(s.path)}, {js_value(s.volume)});')
        elif isinstance(s, ast.PlayMusic):
            self.emit(f'runtime.playMusic({js_value(s.path)});')
        elif isinstance(s, ast.StopMusic):
            self.emit("runtime.stopMusic();")
        elif isinstance(s, ast.SetVolume):
            self.emit(f'runtime.volume({js_value(s.volume)});')
        elif isinstance(s, ast.Score):
            op = "+" if s.operation == "add" else "-"
            self.emit(f'runtime.set("score", runtime.vars.score {op} {js_value(s.amount)});')
        elif isinstance(s, ast.Health):
            self.emit(f'runtime.health("{s.name}", {js_value(s.amount)}, "{s.operation}");')
        elif isinstance(s, ast.Wait):
            self.emit(f'runtime.wait({js_value(s.seconds)}, () => {{}});')
        elif isinstance(s, ast.Pause):
            self.emit("runtime.pause();")
        elif isinstance(s, ast.Resume):
            self.emit("runtime.resume();")
        elif isinstance(s, ast.Restart):
            self.emit("runtime.restart();")
        elif isinstance(s, ast.EndGame):
            self.emit("runtime.end();")
        elif isinstance(s, ast.Repeat):
            count = js_value(s.count)
            self.emit(f"for (let repeatIndex = 0; repeatIndex < {count}; repeatIndex++) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.Forever):
            self.emit('runtime.on("update", [], () => {')
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("});")
        elif isinstance(s, ast.While):
            self.emit(f"while ({condition_js(s.condition)}) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
        elif isinstance(s, ast.If):
            self.emit(f"if ({condition_js(s.condition)}) {{")
            self.indent += 1
            self.walk_block(s.body)
            self.indent -= 1
            self.emit("}")
            if s.else_body:
                self.emit("else {")
                self.indent += 1
                self.walk_block(s.else_body)
                self.indent -= 1
                self.emit("}")
        elif isinstance(s, ast.Event):
            args = ", ".join(json.dumps(a) for a in s.args)
            if s.name == "every" and len(s.args) >= 2:
                seconds = js_value(parse_value(s.args[0]))
                self.emit(f"window.setInterval(() => {{")
                self.indent += 1
                self.walk_block(s.body)
                self.indent -= 1
                self.emit(f"}}, {seconds} * 1000);")
            else:
                self.emit(f'runtime.on("{s.name}", [{args}], () => {{')
                self.indent += 1
                self.walk_block(s.body)
                self.indent -= 1
                self.emit("});")

    def convert_expr(self, expr: str) -> str:
        import re
        return re.sub(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", lambda m: m.group(1) if m.group(1) in ("true", "false") else f'runtime.vars["{m.group(1)}"]', expr)


def compile_source(source: str, filename: str = "<memory>", title: str | None = None) -> str:
    program = Parser(source, filename).parse()
    SemanticAnalyzer(filename).analyze(program)
    generator = Generator(program)
    setup = generator.generate()
    if title and generator.game_mode:
        generator.config["title"] = title
    if generator.game_mode:
        config = json.dumps(generator.config)
        return f"{setup}\n// SEGD configuration: {config}"
    return setup


def compile_file(input_path: str | Path, output_dir: str | Path | None = None) -> Path:
    input_path = Path(input_path)
    source = input_path.read_text(encoding="utf-8")
    program_js = compile_source(source, str(input_path))
    return export_html(program_js, input_path, output_dir)


def compile_module(input_path: str | Path, output_file: str | Path) -> Path:
    """Compile a general-purpose SEGD entry module and its relative imports to ES modules."""
    input_path = Path(input_path).resolve()
    output_file = Path(output_file).resolve()
    source_root = input_path.parent
    output_root = output_file.parent
    compiled: set[Path] = set()

    def compile_one(source_path: Path):
        source_path = source_path.resolve()
        try:
            relative = source_path.relative_to(source_root)
        except ValueError:
            raise SEGDCompileError(
                str(source_path), 1, "Imported modules must stay inside the project folder.",
                "Move this module under the main .segd file's folder.",
            ) from None
        if source_path in compiled:
            return
        if not source_path.is_file():
            raise SEGDCompileError(str(source_path), 1, "Could not find this imported module.")
        source = source_path.read_text(encoding="utf-8")
        program = Parser(source, str(source_path)).parse()
        SemanticAnalyzer(str(source_path)).analyze(program)
        generator = Generator(program)
        if generator.game_mode:
            raise SEGDCompileError(
                str(source_path), 1, "Game programs compile to HTML5, not standalone JavaScript modules.",
                "Use segd build to export a browser game.",
            )
        javascript = generator.generate()
        destination = output_file if source_path == input_path else output_root / relative.with_suffix(".mjs")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(javascript + "\n", encoding="utf-8")
        compiled.add(source_path)
        for statement in program.statements:
            if isinstance(statement, ast.ImportStatement) and statement.path.endswith(".segd"):
                if Path(statement.path).is_absolute():
                    raise SEGDCompileError(
                        str(source_path), statement.line, "Module imports must use a relative path.",
                        'Example: from "./tools.segd" import helper',
                    )
                compile_one((source_path.parent / statement.path).resolve())

    compile_one(input_path)
    return output_file


def export_html(program_js: str, input_path: Path, output_dir: str | Path | None = None) -> Path:
    from ..runtime.exporter import export_project
    if output_dir is None:
        output_dir = input_path.with_suffix("")
    return export_project(Path(output_dir), program_js, input_path.parent)
