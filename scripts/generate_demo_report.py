from __future__ import annotations

from pathlib import Path

from netperfmon.cli import demo

if __name__ == "__main__":
    demo(Path("data/demo_events.json"))
