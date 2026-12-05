from . import ast
from .errors import SEGDCompileError


class SemanticAnalyzer:
    def __init__(self, filename: str = "<memory>"):
        self.filename = filename
        self.objects: set[str] = set()
        self.variables: set[str] = {"score"}

    def analyze(self, program: ast.Program) -> ast.Program:
        self._block(program.statements)
        return program

    def _block(self, statements: list):
        for statement in statements:
            if isinstance(statement, ast.MakeObject):
                self.objects.add(statement.name)
            elif isinstance(statement, ast.SetVariable):
                self.variables.add(statement.name)
            elif isinstance(statement, ast.MoveObject):
                self._require_object(statement)
            elif isinstance(statement, ast.DeleteObject):
                self._require_object(statement)
            elif isinstance(statement, (ast.Repeat, ast.Forever)):
                self._block(statement.body)
            elif isinstance(statement, ast.If):
                self._block(statement.body)
                self._block(statement.else_body)
            elif isinstance(statement, ast.While):
                self._block(statement.body)
            elif isinstance(statement, ast.Event):
                self._block(statement.body)

    def _require_object(self, statement):
        if statement.name not in self.objects:
            raise SEGDCompileError(
                self.filename,
                statement.line,
                f'Object "{statement.name}" has not been created.',
                f'make player {statement.name}',
            )
