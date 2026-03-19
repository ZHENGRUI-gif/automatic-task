import argparse
import time

from autoquest_bot.core.runtime import RuntimeProfileConfig, build_profile
from autoquest_bot.task.task_executor import TaskExecutor


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="autoquest-bot")
    parser.add_argument("--profile", default="fake", choices=["fake", "unity_dxcam"])
    parser.add_argument("--tick-hz", type=float, default=5.0)
    parser.add_argument("--window-title", default="AutoQuest Demo")
    parser.add_argument("--capture-fps", type=int, default=60)
    parser.add_argument(
        "--anchors",
        default=None,
        help="Path to UI anchors config JSON (ROIs + templates).",
    )
    return parser


def main() -> int:
    args = _build_parser().parse_args()

    cfg = RuntimeProfileConfig(
        name=args.profile,
        window_title=args.window_title,
        capture_fps=args.capture_fps,
    )
    profile = build_profile(cfg)
    executor = TaskExecutor(profile=profile, anchors_path=args.anchors)

    tick_s = 1.0 / max(0.5, float(args.tick_hz))
    while True:
        t0 = time.time()
        executor.tick()
        dt = time.time() - t0
        if dt < tick_s:
            time.sleep(tick_s - dt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
