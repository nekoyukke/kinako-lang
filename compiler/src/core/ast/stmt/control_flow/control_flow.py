from abc import ABC

from src.core.ast.expr import Expr
from dataclasses import dataclass
from src.core.ast.stmt.stmt import Stmt

@dataclass(frozen=True)
class ControlFlowStmt(Stmt, ABC):
    pass

@dataclass(frozen=True)
class BreakStmt(ControlFlowStmt):
    pass

@dataclass(frozen=True)
class ContiueStmt(ControlFlowStmt):
    pass

@dataclass(frozen=True)
class YieldStmt(ControlFlowStmt):
    value: Expr

@dataclass(frozen=True)
class ReturnStmt(ControlFlowStmt):
    value: Expr
