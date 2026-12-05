from src.core.ast.expr import Expr
from dataclasses import dataclass
from src.core.ast.stmt.stmt import Stmt
from src.core.ast.type import TypeExpr

@dataclass(frozen=True)
class FnStmt(Stmt):
    name: str
    args: tuple[TypeExpr]
    ret_type: Expr
    body: Stmt
