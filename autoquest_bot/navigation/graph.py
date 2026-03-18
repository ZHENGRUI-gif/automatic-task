from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class NodeRef:
    floor: str
    node: str


@dataclass(frozen=True)
class Connection:
    from_ref: NodeRef
    to_ref: NodeRef
    type: str


class MapGraph:
    def __init__(self, connections: list[Connection]) -> None:
        self._connections = connections

    def find_connection(self, from_floor: str, to_floor: str) -> Connection | None:
        for c in self._connections:
            if c.from_ref.floor == from_floor and c.to_ref.floor == to_floor:
                return c
        return None
