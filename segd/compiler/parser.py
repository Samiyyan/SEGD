from .lexer import Line, lex
from .errors import SEGDCompileError
from . import ast


def parse_value(text: str):
    text = text.strip()
    if text.startswith('"') and text.endswith('"'):
        return text[1:-1]
    if text.startswith("'") and text.endswith("'"):
        return text[1:-1]
    low = text.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        return float(text) if "." in text else int(text)
    except ValueError:
        return text


class Parser:
    def __init__(self, source: str, filename: str = "<memory>"):
        self.lines = lex(source)
        self.filename = filename

    def error(self, line: Line, message: str, suggestion: str = ""):
        raise SEGDCompileError(self.filename, line.number, message, suggestion)

    def parse(self) -> ast.Program:
        statements, _ = self.parse_block(0, 0)
        return ast.Program(statements)

    def parse_block(self, index: int, indent: int) -> tuple[list, int]:
        statements = []
        while index < len(self.lines):
            line = self.lines[index]
            if line.indent < indent:
                break
            if line.indent > indent:
                self.error(line, "Unexpected indentation.", "Remove extra spaces at the start of this line.")
            statement, index = self.parse_statement(line, index)
            statements.append(statement)
        return statements, index

    def parse_statement(self, line: Line, index: int):
        w = line.words
        first = w[0].lower() if w else ""

        if first == "game":
            if len(w) >= 3:
                key = w[1].lower()
                value_words = w[2:]
                value = parse_value(" ".join(value_words).strip('"'))
                if key in ("width", "height", "fps"):
                    if not isinstance(value, (int, float)):
                        self.error(line, f"{key} must be a number.", f'game {key} 960')
                return ast.GameConfig(line.number, key, value), index + 1
            self.error(line, "A game setting needs a name and a value.", 'Example: game width 960')

        if first == "set":
            if len(w) >= 5 and w[1].lower() == "health":
                return ast.Health(line.number, w[2], parse_value(" ".join(w[4:])), "set"), index + 1
            if len(w) >= 5 and w[3].lower() == "to":
                return ast.ObjectProperty(line.number, w[1], w[2].lower(), parse_value(" ".join(w[4:]))), index + 1
            if len(w) >= 4 and w[2].lower() == "to":
                name = w[1]
                raw = " ".join(w[3:])
                return ast.SetVariable(line.number, name, parse_value(raw), any(v in raw for v in "+-*/%><") or len(w) > 4), index + 1
            self.error(line, "Set needs a variable name and a value.", 'Example: set score to 0')

        if first == "make":
            kind = w[1].lower() if len(w) > 1 else ""
            name = w[2] if len(w) > 2 else ""
            if not kind or not name:
                self.error(line, "Make needs an object type and name.", 'Example: make player hero')
            x = y = 0
            width = height = 32
            image = None
            color = "#58a6ff"
            i = 3
            while i < len(w):
                word = w[i].lower()
                if word == "at" and i + 2 < len(w):
                    x, y = parse_value(w[i + 1]), parse_value(w[i + 2]); i += 3
                elif word == "size" and i + 2 < len(w):
                    width, height = parse_value(w[i + 1]), parse_value(w[i + 2]); i += 3
                elif word == "image" and i + 1 < len(w):
                    image = w[i + 1]; i += 2
                elif word == "color" and i + 1 < len(w):
                    color = w[i + 1]; i += 2
                else:
                    i += 1
            return ast.MakeObject(line.number, kind, name, x, y, width, height, image, color), index + 1

        if first == "delete" and len(w) >= 2:
            return ast.DeleteObject(line.number, w[1]), index + 1
        if first in ("hide", "show") and len(w) >= 2:
            return ast.Visibility(line.number, w[1], first == "show"), index + 1

        if first == "move" and len(w) >= 3:
            name, direction = w[1], w[2].lower()
            amount = parse_value(w[3]) if len(w) > 3 and w[3].lower() != "speed" else 1
            speed = None
            if "speed" in [x.lower() for x in w]:
                pos = [x.lower() for x in w].index("speed")
                if pos + 1 < len(w):
                    speed = parse_value(w[pos + 1])
            return ast.MoveObject(line.number, name, direction, amount, speed), index + 1

        if first == "jump" and len(w) >= 2:
            force = parse_value(w[3]) if len(w) >= 4 and w[2].lower() == "force" else 500
            return ast.JumpObject(line.number, w[1], force), index + 1

        if first == "set" and len(w) >= 4:
            pass

        if first == "set" and len(w) >= 5:
            pass

        if first == "display" or first == "say":
            content = " ".join(w[1:])
            text = content
            x = y = 20
            size = 24
            color = "white"
            if " at " in f" {content} ":
                left, rest = content.rsplit(" at ", 1)
                text = left
                parts = rest.split()
                if len(parts) >= 2:
                    x, y = parse_value(parts[0]), parse_value(parts[1])
            text = text.strip('"')
            return ast.Display(line.number, text, x, y, size, color), index + 1

        if first == "play" and len(w) >= 3:
            if w[1].lower() == "sound":
                return ast.PlaySound(line.number, w[2].strip('"')), index + 1
            if w[1].lower() == "music":
                return ast.PlayMusic(line.number, w[2].strip('"'), True), index + 1
        if first == "stop" and len(w) >= 2 and w[1].lower() == "music":
            return ast.StopMusic(line.number), index + 1
        if first == "volume" and len(w) >= 2:
            return ast.SetVolume(line.number, parse_value(w[1])), index + 1

        if first == "add" and len(w) >= 2:
            amount = parse_value(w[1])
            return ast.Score(line.number, amount, "add"), index + 1
        if first == "subtract" and len(w) >= 2:
            return ast.Score(line.number, parse_value(w[1]), "subtract"), index + 1
        if first == "set" and len(w) >= 5 and w[1].lower() == "health":
            pass
        if first in ("pause", "resume", "restart"):
            return (ast.Pause(line.number) if first == "pause" else ast.Resume(line.number) if first == "resume" else ast.Restart(line.number)), index + 1
        if first in ("end", "quit") and len(w) >= 2 and w[1].lower() == "game":
            return ast.EndGame(line.number), index + 1

        if first == "wait" and len(w) >= 2:
            return ast.Wait(line.number, parse_value(w[1])), index + 1

        if first == "repeat" and len(w) >= 3:
            body, next_index = self.parse_child_block(index)
            return ast.Repeat(line.number, parse_value(w[1]), body), next_index
        if first == "forever":
            body, next_index = self.parse_child_block(index)
            return ast.Forever(line.number, body), next_index
        if first == "while":
            body, next_index = self.parse_child_block(index)
            return ast.While(line.number, w[1:], body), next_index
        if first == "if":
            body, next_index = self.parse_child_block(index)
            else_body = []
            if next_index < len(self.lines):
                next_line = self.lines[next_index]
                if next_line.indent == line.indent and next_line.words and next_line.words[0].lower() == "else":
                    else_body, next_index = self.parse_child_block(next_index)
            return ast.If(line.number, w[1:], body, else_body), next_index
        if first == "else":
            self.error(line, "Else must follow an if block.", "Put else directly below the matching if block.")

        if first == "on":
            if len(w) < 2:
                self.error(line, "An event needs a name.", "Example: on start")
            name = w[1].lower()
            args = list(w[2:])
            body, next_index = self.parse_child_block(index)
            return ast.Event(line.number, name, args, body), next_index

        if first == "every":
            if len(w) >= 3:
                body, next_index = self.parse_child_block(index)
                return ast.Event(line.number, "every", [w[1], w[2]], body), next_index

        self.error(line, f'I do not understand "{line.text}".', "Check the command spelling or read the language guide.")

    def parse_child_block(self, index: int):
        parent = self.lines[index]
        child_indent = parent.indent + 2
        if index + 1 >= len(self.lines) or self.lines[index + 1].indent <= parent.indent:
            self.error(parent, "This block needs indented commands below it.", "Add two or four spaces before the commands inside the block.")
        actual_indent = self.lines[index + 1].indent
        return self.parse_block(index + 1, actual_indent)
