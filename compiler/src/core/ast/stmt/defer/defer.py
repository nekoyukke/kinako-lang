from src.core.ast.expr import Expr
from dataclasses import dataclass
from src.core.ast.stmt.stmt import Stmt

@dataclass(frozen=True)
class DeferStmt(Stmt):
    value:Expr
