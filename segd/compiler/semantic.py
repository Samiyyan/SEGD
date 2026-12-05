from . import ast
from .errors import SEGDCompileError
from .expressions import Expr


class SemanticAnalyzer:
    def __init__(self, filename: str = "<memory>"):
        self.filename = filename
        self.objects: set[str] = set()
        self.variables: set[str] = set()
        self.constants: set[str] = set()
        self.functions: set[str] = set()
        self.class_depth = 0
        self.function_depth = 0
        self.async_depth = 0
        self.scope_depth = 0
        self.game_mode = False

    def analyze(self, program: ast.Program) -> ast.Program:
        self.game_mode = any(
            isinstance(statement, (ast.GameConfig, ast.MakeObject, ast.MoveObject, ast.Event, ast.Display))
            for statement in program.statements
        )
        self._block(program.statements)
        return program

    def _block(self, statements: list):
        for statement in statements:
            if isinstance(statement, ast.MakeObject):
                self.objects.add(statement.name)
            elif isinstance(statement, ast.SetVariable):
                self.variables.add(statement.name)
            elif isinstance(statement, ast.VariableDeclaration):
                if statement.exported and self.scope_depth:
                    self._error(statement, "Export declarations must be at the top level of a module.")
                if statement.name == "std":
                    self._error(statement, '"std" is the built-in standard library and cannot be redeclared.')
                if statement.name in self.variables or statement.name in self.functions:
                    self._error(statement, f'"{statement.name}" is already declared.')
                self._validate_expr(statement.value, statement)
                self._check_type_name(statement.declared_type, statement)
                self.variables.add(statement.name)
                if not statement.mutable:
                    self.constants.add(statement.name)
                inferred = self._literal_type(statement.value)
                expected = {"text": "string", "string": "string", "number": "number", "boolean": "boolean", "bool": "boolean", "list": "array", "array": "array"}.get(statement.declared_type or "")
                if expected and inferred and inferred != expected:
                    self._error(statement, f'Expected a {statement.declared_type}, but this value is a {inferred}.')
            elif isinstance(statement, ast.FunctionDeclaration):
                if statement.exported and self.scope_depth:
                    self._error(statement, "Export declarations must be at the top level of a module.")
                if statement.name == "std" and not self.class_depth:
                    self._error(statement, '"std" is reserved for the built-in standard library.')
                if statement.name in self.functions or statement.name in self.variables:
                    self._error(statement, f'Function "{statement.name}" is already declared.')
                self.functions.add(statement.name)
                previous = self.variables.copy()
                previous_constants = self.constants.copy()
                previous_functions = self.functions.copy()
                self.variables.update(name for name, _ in statement.parameters)
                self._check_type_name(statement.return_type, statement)
                seen_parameters: set[str] = set()
                for parameter, parameter_type in statement.parameters:
                    if parameter in seen_parameters:
                        self._error(statement, f'Parameter "{parameter}" is listed more than once.')
                    seen_parameters.add(parameter)
                    self._check_type_name(parameter_type, statement)
                self.function_depth += 1
                self.scope_depth += 1
                if statement.asynchronous:
                    self.async_depth += 1
                self._block(statement.body)
                if statement.asynchronous:
                    self.async_depth -= 1
                self.scope_depth -= 1
                self.function_depth -= 1
                self.variables = previous
                self.constants = previous_constants
                self.functions = previous_functions
            elif isinstance(statement, ast.ClassDeclaration):
                if statement.name == "std":
                    self._error(statement, '"std" is reserved for the built-in standard library.')
                if statement.exported and self.scope_depth:
                    self._error(statement, "Export declarations must be at the top level of a module.")
                if statement.name in self.variables or statement.name in self.functions:
                    self._error(statement, f'"{statement.name}" is already declared.')
                previous = self.variables.copy()
                previous_constants = self.constants.copy()
                previous_functions = self.functions.copy()
                self.variables.add(statement.name)
                self.class_depth += 1
                self.scope_depth += 1
                self._block(statement.body)
                self.scope_depth -= 1
                self.class_depth -= 1
                self.variables = previous
                self.constants = previous_constants
                self.functions = previous_functions
            elif isinstance(statement, ast.ImportStatement):
                if self.game_mode:
                    self._error(
                        statement,
                        "HTML5 game programs cannot import modules yet.",
                        "Inline the imported code, or use a general-purpose program.",
                    )
                if self.scope_depth:
                    self._error(statement, "Module imports must be at the top level.")
                if "std" in statement.names:
                    self._error(statement, '"std" is reserved for the built-in standard library.')
                for name in statement.names:
                    if name in self.variables or name in self.functions:
                        self._error(statement, f'"{name}" is already declared.')
                self.variables.update(statement.names)
            elif isinstance(statement, ast.Assignment):
                self._validate_expr(statement.value, statement)
                if statement.name.startswith("this.") and self.class_depth:
                    continue
                if statement.name not in self.variables:
                    self._error(statement, f'Variable "{statement.name}" has not been declared.', f'let {statement.name} = value')
                if statement.name in self.constants:
                    self._error(statement, f'Cannot change "{statement.name}" because it was declared with const.')
            elif isinstance(statement, ast.MoveObject):
                self._require_object(statement)
            elif isinstance(statement, ast.DeleteObject):
                self._require_object(statement)
            elif isinstance(statement, (ast.Repeat, ast.Forever)):
                self._nested_block(statement.body)
            elif isinstance(statement, ast.If):
                self._nested_block(statement.body)
                self._nested_block(statement.else_body)
            elif isinstance(statement, ast.While):
                self._nested_block(statement.body)
            elif isinstance(statement, ast.Event):
                self.function_depth += 1
                self.scope_depth += 1
                self._nested_block(statement.body)
                self.scope_depth -= 1
                self.function_depth -= 1
            elif isinstance(statement, ast.ForLoop):
                previous = self.variables.copy()
                previous_constants = self.constants.copy()
                previous_functions = self.functions.copy()
                self.variables.add(statement.name)
                self._block(statement.body)
                self.variables = previous
                self.constants = previous_constants
                self.functions = previous_functions
            elif isinstance(statement, ast.TryCatch):
                self._nested_block(statement.body)
                previous = self.variables.copy()
                previous_constants = self.constants.copy()
                previous_functions = self.functions.copy()
                self.variables.add(statement.error_name)
                self._block(statement.catch_body)
                self.variables = previous
                self.constants = previous_constants
                self.functions = previous_functions
            elif isinstance(statement, ast.IfExpression):
                self._validate_expr(statement.condition, statement)
                self._nested_block(statement.body)
                self._nested_block(statement.else_body)
            elif isinstance(statement, ast.WhileExpression):
                self._validate_expr(statement.condition, statement)
                self._nested_block(statement.body)
            elif isinstance(statement, ast.ReturnStatement):
                if self.function_depth == 0:
                    self._error(statement, "Return can only be used inside a function or event.")
                if statement.value:
                    self._validate_expr(statement.value, statement)
            elif isinstance(statement, ast.ExpressionStatement):
                self._validate_expr(statement.value, statement)
            elif isinstance(statement, ast.ThrowStatement):
                self._validate_expr(statement.value, statement)

    def _require_object(self, statement):
        if statement.name not in self.objects:
            raise SEGDCompileError(
                self.filename,
                statement.line,
                f'Object "{statement.name}" has not been created.',
                f'make player {statement.name}',
            )

    def _error(self, statement, message: str, suggestion: str = ""):
        raise SEGDCompileError(self.filename, statement.line, message, suggestion)

    def _literal_type(self, expression: Expr) -> str | None:
        if expression.kind != "literal":
            return None
        value = expression.value
        if value in ("true", "false"):
            return "boolean"
        if value == "null":
            return "null"
        if isinstance(value, str) and value.startswith(("'", '"', "`")):
            return "string"
        try:
            float(value)
            return "number"
        except (TypeError, ValueError):
            return None

    def _validate_expr(self, expression: Expr, statement):
        if expression.kind == "await" and self.game_mode and self.function_depth == 0:
            self._error(statement, "Top-level await is not supported in HTML5 game programs.")
        if expression.kind == "await" and self.function_depth and not self.async_depth:
            self._error(statement, "Await can only be used inside an async function.")
        for child in expression.children:
            self._validate_expr(child, statement)

    def _check_type_name(self, name: str | None, statement):
        if name and name.lower() not in {"number", "text", "string", "boolean", "bool", "list"}:
            self._error(statement, f'Unknown type "{name}".', "Use number, text, boolean, or list.")

    def _nested_block(self, statements: list):
        variables = self.variables.copy()
        constants = self.constants.copy()
        functions = self.functions.copy()
        self.scope_depth += 1
        self._block(statements)
        self.scope_depth -= 1
        self.variables = variables
        self.constants = constants
        self.functions = functions
