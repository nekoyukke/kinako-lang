from dataclasses import dataclass
from src.core.ast.type import TypeExpr
from enum import Enum, auto

class ParamMode(Enum):
    NON = auto()
    MOVE = auto()
    REF = auto()
    REF_MARKED = auto()

@dataclass(frozen=True)
class TypeParam:
    name: str

@dataclass(frozen=True)
class PermParam:
    name: str

@dataclass(frozen=True)
class Param:
    name: str
    ty: TypeExpr
    mode: ParamMode
