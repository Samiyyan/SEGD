from dataclasses import dataclass, field
from typing import Any
from .expressions import Expr


@dataclass
class Statement:
    line: int


@dataclass
class GameConfig(Statement):
    key: str
    value: Any


@dataclass
class SetVariable(Statement):
    name: str
    value: Any
    expr: bool = False


@dataclass
class MakeObject(Statement):
    kind: str
    name: str
    x: Any = 0
    y: Any = 0
    width: Any = 32
    height: Any = 32
    image: str | None = None
    color: str = "#58a6ff"


@dataclass
class ObjectProperty(Statement):
    name: str
    property: str
    value: Any


@dataclass
class DeleteObject(Statement):
    name: str


@dataclass
class MoveObject(Statement):
    name: str
    direction: str
    amount: Any
    speed: Any | None = None


@dataclass
class JumpObject(Statement):
    name: str
    force: Any


@dataclass
class Visibility(Statement):
    name: str
    visible: bool


@dataclass
class Display(Statement):
    text: str
    x: Any
    y: Any
    size: Any = 24
    color: str = "white"
    variable: bool = False


@dataclass
class PlaySound(Statement):
    path: str
    volume: Any | None = None


@dataclass
class PlayMusic(Statement):
    path: str
    loop: bool = True


@dataclass
class StopMusic(Statement): ...


@dataclass
class SetVolume(Statement):
    volume: Any


@dataclass
class Score(Statement):
    amount: Any
    operation: str = "add"


@dataclass
class Health(Statement):
    name: str
    amount: Any
    operation: str = "add"


@dataclass
class Timer(Statement):
    name: str
    seconds: Any


@dataclass
class RandomValue(Statement):
    name: str
    low: Any
    high: Any


@dataclass
class Pause(Statement): ...


@dataclass
class Resume(Statement): ...


@dataclass
class Restart(Statement): ...


@dataclass
class EndGame(Statement): ...


@dataclass
class ChangeScene(Statement):
    name: str


@dataclass
class Log(Statement):
    value: str


@dataclass
class Wait(Statement):
    seconds: Any


@dataclass
class Repeat(Statement):
    count: Any
    body: list[Statement] = field(default_factory=list)


@dataclass
class Forever(Statement):
    body: list[Statement] = field(default_factory=list)


@dataclass
class While(Statement):
    condition: list[str]
    body: list[Statement] = field(default_factory=list)


@dataclass
class WhileExpression(Statement):
    condition: Expr
    body: list[Statement] = field(default_factory=list)


@dataclass
class If(Statement):
    condition: list[str]
    body: list[Statement] = field(default_factory=list)
    else_body: list[Statement] = field(default_factory=list)


@dataclass
class Event(Statement):
    name: str
    args: list[str]
    body: list[Statement] = field(default_factory=list)


@dataclass
class VariableDeclaration(Statement):
    name: str
    declared_type: str | None
    value: Expr
    mutable: bool
    exported: bool = False


@dataclass
class Assignment(Statement):
    name: str
    value: Expr


@dataclass
class FunctionDeclaration(Statement):
    name: str
    parameters: list[tuple[str, str | None]]
    return_type: str | None
    body: list[Statement] = field(default_factory=list)
    asynchronous: bool = False
    exported: bool = False


@dataclass
class ClassDeclaration(Statement):
    name: str
    body: list[Statement] = field(default_factory=list)
    exported: bool = False


@dataclass
class ReturnStatement(Statement):
    value: Expr | None


@dataclass
class ExpressionStatement(Statement):
    value: Expr


@dataclass
class IfExpression(Statement):
    condition: Expr
    body: list[Statement] = field(default_factory=list)
    else_body: list[Statement] = field(default_factory=list)


@dataclass
class ForLoop(Statement):
    name: str
    iterable: Expr
    body: list[Statement] = field(default_factory=list)


@dataclass
class TryCatch(Statement):
    error_name: str
    body: list[Statement] = field(default_factory=list)
    catch_body: list[Statement] = field(default_factory=list)


@dataclass
class ThrowStatement(Statement):
    value: Expr


@dataclass
class ImportStatement(Statement):
    names: list[str]
    path: str


@dataclass
class Program:
    statements: list[Statement] = field(default_factory=list)
