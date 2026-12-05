from dataclasses import dataclass
import shlex


@dataclass(frozen=True)
class Line:
    number: int
    indent: int
    text: str
    words: tuple[str, ...]


def lex(source: str) -> list[Line]:
    lines: list[Line] = []
    for number, raw in enumerate(source.replace("\r\n", "\n").split("\n"), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        text = raw.strip()
        lexer = shlex.shlex(text, posix=True)
        lexer.whitespace_split = True
        lexer.commenters = ""
        words = tuple(lexer)
        lines.append(Line(number, indent, text, words))
    return lines
