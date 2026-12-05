from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Expr:
    kind: str
    value: object = None
    children: tuple["Expr", ...] = ()


TOKEN = re.compile(
    r'\s*(?:(\d+(?:\.\d+)?)|("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`)|'
    r'([A-Za-z_][A-Za-z0-9_]*)|(===|!==|==|!=|<=|>=|&&|\|\||\*\*|=>|[+\-*/%<>=!.,()[\]]))'
)


class ExpressionParser:
    def __init__(self, source: str, error):
        self.source = source
        self.error = error
        self.tokens: list[tuple[str, str]] = []
        cursor = 0
        while cursor < len(source):
            match = TOKEN.match(source, cursor)
            if not match:
                if source[cursor:].strip() == "":
                    break
                self.error(f'Cannot read expression near "{source[cursor:]}".')
            number, string, name, operator = match.groups()
            kind, value = (
                ("number", number) if number else
                ("string", string) if string else
                ("name", name) if name else
                ("operator", operator)
            )
            self.tokens.append((kind, value))
            cursor = match.end()
        self.index = 0

    def parse(self) -> Expr:
        if not self.tokens:
            self.error("Expected an expression.")
        expression = self._expression(0)
        if self.index != len(self.tokens):
            self.error(f'Unexpected "{self.tokens[self.index][1]}" after the expression.')
        return expression

    def _peek(self) -> tuple[str, str] | None:
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def _take(self) -> tuple[str, str]:
        token = self._peek()
        if token is None:
            self.error("The expression ended too soon.")
        self.index += 1
        return token

    def _expression(self, min_precedence: int) -> Expr:
        kind, value = self._take()
        if kind == "number":
            left = Expr("literal", value)
        elif kind == "string":
            left = Expr("literal", value)
        elif kind == "name":
            if value.lower() == "new":
                left = Expr("new", None, (self._expression(8),))
                kind = ""
            elif value.lower() == "await":
                left = Expr("await", None, (self._expression(8),))
                kind = ""
            elif value.lower() == "not":
                left = Expr("unary", "!", (self._expression(8),))
                kind = ""
            elif value.lower() in ("and", "or"):
                self.error(f'"{value}" must go between two values.')
            elif value.lower() in ("true", "false", "none", "null"):
                left = Expr("literal", {"true": "true", "false": "false", "none": "null", "null": "null"}[value.lower()])
            else:
                left = Expr("name", value)
        elif value in ("!", "-", "+"):
            left = Expr("unary", value, (self._expression(8),))
        elif value == "(":
            left = self._expression(0)
            self._expect(")")
        elif value == "[":
            items = []
            if self._peek() and self._peek()[1] != "]":
                while True:
                    items.append(self._expression(0))
                    if not self._peek() or self._peek()[1] != ",":
                        break
                    self._take()
            self._expect("]")
            left = Expr("array", None, tuple(items))
        else:
            self.error(f'Expected a value, not "{value}".')

        while self._peek():
            token_kind, operator = self._peek()
            if operator == ".":
                self._take()
                member = self._take()
                if member[0] != "name":
                    self.error("A dot must be followed by a property name.")
                left = Expr("member", member[1], (left,))
                continue
            if operator == "(":
                self._take()
                args = []
                if self._peek() and self._peek()[1] != ")":
                    while True:
                        args.append(self._expression(0))
                        if not self._peek() or self._peek()[1] != ",":
                            break
                        self._take()
                self._expect(")")
                left = Expr("call", None, (left, *args))
                continue

            precedence = {
                "or": 1, "||": 1,
                "and": 2, "&&": 2,
                "==": 3, "===": 3, "!=": 3, "!==": 3,
                "<": 4, ">": 4, "<=": 4, ">=": 4,
                "+": 5, "-": 5,
                "*": 6, "/": 6, "%": 6, "**": 7,
            }.get(operator.lower() if token_kind == "name" else operator)
            if precedence is None or precedence < min_precedence:
                break
            self._take()
            right = self._expression(precedence + (0 if operator == "**" else 1))
            mapped = {"and": "&&", "or": "||"}.get(operator.lower(), operator)
            left = Expr("binary", mapped, (left, right))
        return left

    def _expect(self, value: str):
        token = self._take()
        if token[1] != value:
            self.error(f'Expected "{value}" in this expression.')


def parse_expression(source: str, error) -> Expr:
    return ExpressionParser(source, error).parse()


def emit_expression(expression: Expr) -> str:
    if expression.kind == "literal":
        return str(expression.value)
    if expression.kind == "name":
        return str(expression.value)
    if expression.kind == "array":
        return "[" + ", ".join(emit_expression(item) for item in expression.children) + "]"
    if expression.kind == "unary":
        return f"({expression.value}{emit_expression(expression.children[0])})"
    if expression.kind == "await":
        return f"(await {emit_expression(expression.children[0])})"
    if expression.kind == "new":
        constructor = expression.children[0]
        if constructor.kind == "call":
            callee, *args = constructor.children
            return f"new {emit_expression(callee)}({', '.join(emit_expression(arg) for arg in args)})"
        return f"new {emit_expression(constructor)}()"
    if expression.kind == "binary":
        left, right = expression.children
        return f"({emit_expression(left)} {expression.value} {emit_expression(right)})"
    if expression.kind == "member":
        return f"{emit_expression(expression.children[0])}.{expression.value}"
    if expression.kind == "call":
        callee, *args = expression.children
        if callee.kind == "name" and callee.value == "print":
            callee = Expr("member", "print", (Expr("name", "std"),))
        return f"{emit_expression(callee)}({', '.join(emit_expression(arg) for arg in args)})"
    raise ValueError(f"Unknown expression node: {expression.kind}")
