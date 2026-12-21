"""Fail when the manifests disagree on the lfx pin or the plugin version."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PINNED_FILES = [".claude-plugin/plugin.json", ".mcp.json", "gemini-extension.json", "bob/mcp.json", "README.md"]
PIN = re.compile(r"lfx==([0-9][0-9A-Za-z.]*)")


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def pins() -> dict[str, set[str]]:
    return {path: set(PIN.findall(read(path))) for path in PINNED_FILES}


def versions() -> dict[str, str]:
    marketplace = json.loads(read(".claude-plugin/marketplace.json"))
    return {
        ".claude-plugin/plugin.json": json.loads(read(".claude-plugin/plugin.json"))["version"],
        ".claude-plugin/marketplace.json": marketplace["plugins"][0]["version"],
        ".codex-plugin/plugin.json": json.loads(read(".codex-plugin/plugin.json"))["version"],
        "gemini-extension.json": json.loads(read("gemini-extension.json"))["version"],
    }


def main() -> int:
    problems = []
    found = pins()
    missing = [path for path, values in found.items() if not values]
    if missing:
        problems.append(f"No lfx pin in: {', '.join(missing)}")
    all_pins = set().union(*found.values())
    if len(all_pins) > 1:
        problems.append(f"Different lfx pins: {found}")
    seen = versions()
    if len(set(seen.values())) > 1:
        problems.append(f"Different plugin versions: {seen}")
    for problem in problems:
        sys.stderr.write(problem + "\n")
    if not problems:
        sys.stdout.write(f"lfx pin {all_pins.pop()}, plugin version {next(iter(seen.values()))}\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
