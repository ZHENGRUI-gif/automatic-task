from __future__ import annotations

from autoquest_bot.actions.combat import auto_combat_tick
from autoquest_bot.core.runtime import RuntimeProfile
from autoquest_bot.navigation.graph import Connection, MapGraph, NodeRef
from autoquest_bot.navigation.navigator import Navigator, Target
from autoquest_bot.perception.floor import FloorManager
from autoquest_bot.perception.ui_detector import UiDetector
from autoquest_bot.task.state_machine import BotState, StateMachine


class TaskExecutor:
    def __init__(self, profile: RuntimeProfile, *, anchors_path: str | None = None) -> None:
        self._profile = profile
        self._ui = UiDetector(profile.vision, anchors_path=anchors_path)
        self._floor = FloorManager()
        self._sm = StateMachine()
        self._combat_step = 0

        self._graph = MapGraph(
            connections=[
                Connection(
                    from_ref=NodeRef(floor="F1", node="elevator_A"),
                    to_ref=NodeRef(floor="F2", node="elevator_A"),
                    type="elevator",
                ),
                Connection(
                    from_ref=NodeRef(floor="F2", node="elevator_A"),
                    to_ref=NodeRef(floor="F1", node="elevator_A"),
                    type="elevator",
                ),
            ]
        )
        self._nav = Navigator(graph=self._graph, input_ctrl=self._profile.input)
        self._target = Target(ref=NodeRef(floor="F2", node="target"))

    def tick(self) -> None:
        frame = self._profile.capture.grab()
        snapshot = self._ui.detect(frame)
        state = self._sm.update(snapshot)

        if state == BotState.LOADING:
            print("[sm] loading ...")
            return

        if state == BotState.DIALOG:
            print("[sm] dialog advance")
            self._profile.input.key_tap("space", hold_s=0.02)
            return

        if state == BotState.BATTLE:
            print("[sm] battle tick")
            auto_combat_tick(self._profile.input, self._combat_step)
            self._combat_step += 1
            return

        current_floor = self._floor.get_floor(snapshot) or "F1"
        print(f"[sm] nav floor={current_floor}")
        self._nav.go_to(current_floor=current_floor, target=self._target)
