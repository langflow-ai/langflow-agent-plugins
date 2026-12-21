"""Fail when the manifests disagree on the lfx source or the plugin version."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERVER_FILES = [".claude-plugin/plugin.json", ".mcp.json", "gemini-extension.json", "bob/mcp.json"]
README_SOURCE = re.compile(r"uvx (?:--\S+ )*--from (\S+) python")


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def server_source(path: str) -> str | None:
    args = json.loads(read(path))["mcpServers"]["langflow"]["args"]
    return args[args.index("--from") + 1] if "--from" in args else None


def sources() -> dict[str, set[str]]:
    found = {path: {source} if (source := server_source(path)) else set() for path in SERVER_FILES}
    found["README.md"] = {match.strip("\"'") for match in README_SOURCE.findall(read("README.md"))}
    return found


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
    found = sources()
    missing = [path for path, values in found.items() if not values]
    if missing:
        problems.append(f"No lfx source in: {', '.join(missing)}")
    all_sources = set().union(*found.values())
    if len(all_sources) > 1:
        problems.append(f"Different lfx sources: {found}")
    seen = versions()
    if len(set(seen.values())) > 1:
        problems.append(f"Different plugin versions: {seen}")
    for problem in problems:
        sys.stderr.write(problem + "\n")
    if not problems:
        sys.stdout.write(f"lfx source {all_sources.pop()}, plugin version {next(iter(seen.values()))}\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
