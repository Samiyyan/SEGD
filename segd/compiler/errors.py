from dataclasses import dataclass


@dataclass
class SEGDCompileError(Exception):
    filename: str
    line: int
    message: str
    suggestion: str = ""

    def __str__(self) -> str:
        base = f"{self.filename}:{self.line}: {self.message}"
        if self.suggestion:
            base += f"\n  Try: {self.suggestion}"
        return base
