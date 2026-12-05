from abc import ABC
from dataclasses import dataclass

from src.core.ast import Node
from src.core.ast.path import Path

@dataclass(frozen=True)
class Expr(Node, ABC):
    pass

@dataclass(frozen=True)
class PathExpr(Expr):
    path: Path
