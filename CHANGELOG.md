# Changelog

All notable changes to the Langflow plugins for coding agents are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). Every manifest carries the same plugin version, and each version pins one `lfx` version.

## [Unreleased]

### Changed

- The skill asks the agent to confirm the tools that change or remove your work also when it calls them through `batch`, to save one version per change you asked for, and to tell you before a save deletes the oldest version. It also explains that the evaluation tools are missing when the Langflow server turns evaluations off.
- The README warns that Codex's automatic approval also runs the tools that delete your work, asks for an `https://` address for a server on another machine, and gives a connection check for tool groups without `list_flows`.

### Security

- CI fails when a pre-release `lfx` pin lacks `--prerelease=allow`, when a release pin keeps it, or when the newest version in this changelog is not the manifests' version.
- CI runs the Claude Code and Gemini CLI validators at pinned versions.

### Removed

- The `nightly` branch, which ran the newest Langflow nightly (`lfx@latest`). Until each Langflow release, `main` pins a tested nightly, so testers install `main` with the usual commands.

## [0.2.0-dev.17] - 2026-12-29

Pre-release. Until Langflow 1.15.0 ships, the plugin runs the Langflow nightly `lfx==1.15.0.dev17`. On the release day, version 0.2.0 pins `lfx==1.15.0`; the install commands do not change.

### Added

- The Langflow 1.15 tools: projects, flow versions and restore, run traces, models, global variable names, the flow security scan, the flows open in the browser, and opening Langflow pages. With the `all` tool groups, also files, knowledge bases, schedules, evaluations and API keys.
- `langflow` skill v2: the agent finds the flow on screen, saves a version before a change you may undo, reads the run trace when a run fails, scans a flow before you share it, opens Langflow pages, and tells Langflow when it finished editing.

### Changed

- Pins `lfx==1.15.0.dev17` with `--prerelease=allow` (was `lfx==1.14.1`).
- The README lists the supported Langflow versions (1.14 and later; the live canvas and page opening need 1.15), the tool counts per tool group, and what the plugin sends and to where.
- Gemini CLI: answer `default` for the tool groups. An empty answer works, but Gemini CLI then reports a missing setting after every install and update.

### Fixed

- After an authentication error, the agent stops and asks you to check the API key and the server URL. Gemini CLI, which did not always load the skill, called `login` with a guessed username and password; `GEMINI.md` now carries the rules that must always apply.

### Security

- The CI workflow pins its GitHub Actions to commit SHAs.

## [0.1.0] - 2026-12-21

First release.

### Added

- Plugins for Claude Code, Codex and Gemini CLI, installed by link from this repository, and for IBM Bob 2.3.0 and later, installed from a clone.
- Each plugin starts `lfx-mcp` with `uvx --from lfx==1.14.1` and asks for the Langflow server URL, the API key and the tool groups. Claude Code and Gemini CLI keep the key in the system credential store; Codex and Bob read it from the environment.
- `langflow` skill for building, running and checking flows, and `GEMINI.md` for Gemini CLI.
- CI: every JSON file parses, all manifests agree on the `lfx` source and the plugin version, and the Claude Code and Gemini CLI validators pass.

[Unreleased]: https://github.com/langflow-ai/langflow-agent-plugins/compare/v0.2.0-dev.17...HEAD
[0.2.0-dev.17]: https://github.com/langflow-ai/langflow-agent-plugins/compare/v0.1.0...v0.2.0-dev.17
[0.1.0]: https://github.com/langflow-ai/langflow-agent-plugins/releases/tag/v0.1.0
