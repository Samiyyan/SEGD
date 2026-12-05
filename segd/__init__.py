"""SEGD - Software Engine for General Development."""

from .compiler.compiler import compile_source, compile_file, compile_module
from .compiler.errors import SEGDCompileError

__version__ = "0.2.0"

__all__ = ["compile_source", "compile_file", "compile_module", "SEGDCompileError", "__version__"]
