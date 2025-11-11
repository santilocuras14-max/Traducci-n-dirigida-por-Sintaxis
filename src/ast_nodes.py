from dataclasses import dataclass, field
from typing import Any, List, Optional

@dataclass
class AST:
    tag: str
    value: Any = None
    children: List['AST'] = field(default_factory=list)
    val: Optional[float] = None  # atributo sintetizado

    def pretty(self, level:int=0) -> str:
        pad = '  ' * level
        head = f"{pad}{self.tag}"
        if self.value is not None:
            head += f"({self.value})"
        if self.val is not None:
            head += f" [val={self.val}]"
        lines = [head]
        for c in self.children:
            lines.append(c.pretty(level+1))
        return '\n'.join(lines)

def mk(tag: str, *children: 'AST', value=None, val=None) -> AST:
    node = AST(tag=tag, value=value, children=list(children), val=val)
    return node
