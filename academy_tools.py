from __future__ import annotations

import json
import os
import shutil
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def copy_text(text: str) -> dict[str, Any]:
    commands: list[list[str]] = []
    if os.name == "nt":
        commands.append(["powershell", "-NoProfile", "-Command", "Set-Clipboard"])
    else:
        for name in ("pbcopy", "wl-copy", "xclip"):
            executable = shutil.which(name)
            if executable:
                commands.append([executable, "-selection", "clipboard"] if name == "xclip" else [executable])
                break
    for command in commands:
        try:
            result = subprocess.run(command, input=text, text=True, capture_output=True, timeout=15, check=False)
            if result.returncode == 0:
                return {"ok": True, "message": "Copied to clipboard."}
        except (OSError, subprocess.TimeoutExpired):
            continue
    cache = Path.home() / ".cache" / "spring-academy"
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / "copied-content.txt"
    path.write_text(text, encoding="utf-8")
    return {"ok": False, "message": f"Clipboard unavailable; saved to {path}."}


class ProgressStore:
    def __init__(self, root: Path) -> None:
        self.path = root / ".data" / "progress.json"
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> dict[str, Any]:
        if not self.path.exists():
            return {"studied": {}, "reviewed": {}}
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return {"studied": data.get("studied", {}), "reviewed": data.get("reviewed", {})}
        except (OSError, json.JSONDecodeError):
            return {"studied": {}, "reviewed": {}}

    def mark_studied(self, track: str, topic_id: str) -> dict[str, Any]:
        data = self.load()
        data["studied"][f"{track}:{topic_id}"] = datetime.now(UTC).isoformat()
        self.save(data)
        return data

    def mark_reviewed(self, track: str, topic_id: str, rating: int) -> dict[str, Any]:
        data = self.load()
        entry = data["reviewed"].setdefault(f"{track}:{topic_id}", {"attempts": 0, "ratings": []})
        entry["attempts"] += 1
        entry["ratings"].append({"rating": max(1, min(5, int(rating))), "at": datetime.now(UTC).isoformat()})
        self.save(data)
        return data

    def save(self, data: dict[str, Any]) -> None:
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, indent=2), encoding="utf-8")
        temporary.replace(self.path)
