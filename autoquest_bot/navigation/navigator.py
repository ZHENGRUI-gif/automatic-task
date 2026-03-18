from __future__ import annotations

from dataclasses import dataclass

from autoquest_bot.actions.interact import use_elevator
from autoquest_bot.actions.move import move_forward, turn
from autoquest_bot.core.input import InputController
from autoquest_bot.navigation.graph import MapGraph, NodeRef


@dataclass(frozen=True)
class Target:
    ref: NodeRef


class Navigator:
    def __init__(self, graph: MapGraph, input_ctrl: InputController) -> None:
        self._graph = graph
        self._input = input_ctrl
        self._progress = 0

    def go_to(self, current_floor: str, target: Target) -> None:
        if current_floor != target.ref.floor:
            conn = self._graph.find_connection(current_floor, target.ref.floor)
            if conn is None:
                print(f"[nav] no connection {current_floor} -> {target.ref.floor}")
                return
            print(f"[nav] cross-floor via {conn.type} {conn.from_ref.node}")
            self._move_to(conn.from_ref)
            use_elevator(self._input, target.ref.floor)
            self._progress = 0
            return

        self._move_to(target.ref)

    def _move_to(self, node: NodeRef) -> None:
        if self._progress == 0:
            print(f"[nav] moving to {node.floor}:{node.node}")
        turn(self._input, dx=10 if (self._progress % 2 == 0) else -8)
        move_forward(self._input, t_s=0.2)
        self._progress += 1
        if self._progress >= 5:
            print(f"[nav] arrived {node.floor}:{node.node}")
