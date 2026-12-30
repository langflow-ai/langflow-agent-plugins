# Releasing

Each plugin pins the `lfx` version that `uvx` runs. Bump the pin when a Langflow release ships a new `lfx`, on the day that `lfx` version reaches PyPI: that release's Langflow docs tell users to download it.

Every change reaches `main` through a pull request, with one approval from a code owner (see `.github/CODEOWNERS`) and a green Validate run. Nobody can push to `main` directly.

1. Replace `lfx==<old>` with `lfx==<new>` in these files:
    - `.claude-plugin/plugin.json`
    - `.mcp.json`
    - `gemini-extension.json`
    - `bob/mcp.json`
    - `README.md` (the download command)

    A nightly pin, such as `lfx==1.15.0.dev17`, also needs `--prerelease=allow` before `--from` in each file, because a nightly depends on other pre-release packages. Remove it when you pin a released version: CI fails when a pre-release pin lacks the flag or a release pin keeps it.
2. Set the same new plugin version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `gemini-extension.json` (`<next-version>-dev.<N>` for a nightly pin, such as `0.2.0-dev.17`). Claude Code keeps users on the old version until this changes.
3. Check that no old pin is left: `git grep -n "lfx=="`.
4. Run `claude plugin validate . --strict` and `gemini extensions validate .`.
5. Install the plugin in each agent from your branch and ask it to list your flows.
6. Add the version to `CHANGELOG.md`, tag it `v<plugin-version>`, and publish a GitHub release from the tag with that entry. Mark a `-dev` version as a pre-release.

Starting with `lfx==1.15.0`, the server reads `LANGFLOW_MCP_TOOLSETS` to choose its tool groups. Claude Code and Gemini CLI take it as a plugin setting (`userConfig.toolsets`, and the `LANGFLOW_MCP_TOOLSETS` setting), Codex passes it through `env_vars` in `.mcp.json`, and Bob users add it to `bob/mcp.json`. CI runs `.github/scripts/check_consistency.py`, which fails when the manifests disagree on the pin, the pre-release flag, or the version, or when the newest version in `CHANGELOG.md` is not the manifests' version. CI runs the Claude Code and Gemini CLI validators at the versions pinned in `.github/workflows/validate.yml`; bump them after you test with a newer agent.

## Channels

`main` is the only branch users install. It pins a released `lfx` version; before a Langflow release, it pins a tested nightly with `--prerelease=allow`, such as `lfx==1.15.0.dev17` with plugin version `0.2.0-dev.17`. To test a newer nightly, bump the pin and the version on `main` as described above.

To test a Langflow change that has not reached a nightly, use a temporary branch whose manifests run `uvx --from "git+https://github.com/langflow-ai/langflow@<sha>#subdirectory=src/lfx" lfx-mcp`. Install it by ref (`langflow-ai/langflow-agent-plugins#<branch>` in Claude Code, `--ref <branch>` in Codex and Gemini CLI, `git clone -b <branch>` for Bob), and delete the branch once the change is in a nightly.
