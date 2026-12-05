"""SEGD - Super Easy Game Development."""

from .compiler.compiler import compile_source, compile_file
from .compiler.errors import SEGDCompileError

__version__ = "0.1.0"

__all__ = ["compile_source", "compile_file", "SEGDCompileError", "__version__"]
