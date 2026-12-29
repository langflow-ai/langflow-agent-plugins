"""Fail when the manifests disagree on the lfx source, the pre-release flag, or the plugin version."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERVER_FILES = [".claude-plugin/plugin.json", ".mcp.json", "gemini-extension.json", "bob/mcp.json"]
README_SOURCE = re.compile(r"uvx (?:--\S+ )*--from (\S+) python")
README_COMMAND = re.compile(r"uvx (?:--\S+ )*--from \S+ python")
PRERELEASE_FLAG = "--prerelease=allow"
PRERELEASE_PIN = re.compile(r"^lfx==\d+(?:\.\d+)*(?:a|b|rc|\.dev)\d+$")
RELEASE_PIN = re.compile(r"^lfx==\d+(?:\.\d+)*$")
CHANGELOG_VERSION = re.compile(r"^## \[(?!Unreleased\])([^\]]+)\]", re.MULTILINE)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def server_source(path: str) -> str | None:
    args = json.loads(read(path))["mcpServers"]["langflow"]["args"]
    return args[args.index("--from") + 1] if "--from" in args else None


def server_flag(path: str) -> bool:
    return PRERELEASE_FLAG in json.loads(read(path))["mcpServers"]["langflow"]["args"]


def prerelease_flags() -> dict[str, set[bool]]:
    found = {path: {server_flag(path)} for path in SERVER_FILES}
    found["README.md"] = {PRERELEASE_FLAG in command for command in README_COMMAND.findall(read("README.md"))}
    return found


def flag_problems(source: str, flags: dict[str, set[bool]]) -> list[str]:
    values = set().union(*flags.values())
    if len(values) > 1:
        return [f"{PRERELEASE_FLAG} is in some files and not in others: {flags}"]
    if PRERELEASE_PIN.match(source) and values != {True}:
        return [f"{source} is a pre-release pin and needs {PRERELEASE_FLAG} in every file"]
    if RELEASE_PIN.match(source) and values == {True}:
        return [f"{source} is a release pin: remove {PRERELEASE_FLAG} from every file"]
    return []


def changelog_version() -> str | None:
    match = CHANGELOG_VERSION.search(read("CHANGELOG.md"))
    return match.group(1) if match else None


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
    if len(all_sources) == 1:
        problems.extend(flag_problems(next(iter(all_sources)), prerelease_flags()))
    seen = versions()
    if len(set(seen.values())) > 1:
        problems.append(f"Different plugin versions: {seen}")
    elif (latest := changelog_version()) != next(iter(seen.values())):
        problems.append(f"CHANGELOG.md's newest version is {latest}, the manifests say {next(iter(seen.values()))}")
    for problem in problems:
        sys.stderr.write(problem + "\n")
    if not problems:
        sys.stdout.write(f"lfx source {all_sources.pop()}, plugin version {next(iter(seen.values()))}\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
