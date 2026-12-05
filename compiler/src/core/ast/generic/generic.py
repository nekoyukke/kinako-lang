from dataclasses import dataclass

from src.core.ast.param.parm import TypeParam, PermParam

@dataclass(frozen=True)
class Generics:
    type_params: tuple[TypeParam, ...] # <T, U>
    perm_params: tuple[PermParam, ...] # <R>（Right 多相用）
