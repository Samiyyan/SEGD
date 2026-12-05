from dataclasses import dataclass, field
from typing import Any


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
class Program:
    statements: list[Statement] = field(default_factory=list)
