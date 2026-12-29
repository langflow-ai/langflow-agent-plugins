# Releasing

Each plugin pins the `lfx` version that `uvx` runs. Bump the pin when a Langflow release ships a new `lfx`.

1. Replace `lfx==<old>` with `lfx==<new>` in these files:
    - `.claude-plugin/plugin.json`
    - `.mcp.json`
    - `gemini-extension.json`
    - `bob/mcp.json`
    - `README.md` (the download command)

    A nightly pin, such as `lfx==1.15.0.dev17`, also needs `--prerelease=allow` before `--from` in each file, because a nightly depends on other pre-release packages. Remove it when you pin a released version.
2. Set the same new plugin version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `gemini-extension.json` (`<next-version>-dev.<N>` for a nightly pin, such as `0.2.0-dev.17`). Claude Code keeps users on the old version until this changes.
3. Check that no old pin is left: `git grep -n "lfx=="`.
4. Run `claude plugin validate . --strict` and `gemini extensions validate .`.
5. Install the plugin in each agent from your branch and ask it to list your flows.
6. Add the version to `CHANGELOG.md`, tag it `v<plugin-version>`, and publish a GitHub release from the tag with that entry. Mark a `-dev` version as a pre-release.

Starting with `lfx==1.15.0`, the server reads `LANGFLOW_MCP_TOOLSETS` to choose its tool groups. Claude Code and Gemini CLI take it as a plugin setting (`userConfig.toolsets`, and the `LANGFLOW_MCP_TOOLSETS` setting), Codex passes it through `env_vars` in `.mcp.json`, and Bob users add it to `bob/mcp.json`. CI runs `.github/scripts/check_consistency.py`, which fails when the manifests disagree on the pin or the version.

## Channels

| Channel | Where | `lfx` source | For |
|---|---|---|---|
| Official | `main`, tagged `v<plugin-version>` | A released pin, `lfx==<version>`; before a release, a tested nightly pin with `--prerelease=allow` | Users; the README and the Langflow docs install it |
| Nightly | `nightly` branch | `--prerelease=allow --from lfx@latest`, the newest nightly on PyPI | Testing each new nightly before `main` pins it |

Testers install the nightly channel by ref: `langflow-ai/langflow-agent-plugins#nightly` in Claude Code, `--ref nightly` in Codex and Gemini CLI, `git clone -b nightly` for Bob. The branch carries its own manifests and version (`<next-version>-nightly.N`); after a change on `main`, merge `main` into it and keep its source and version.

To test a Langflow change that has not reached a nightly, use a temporary branch whose manifests run `uvx --from "git+https://github.com/langflow-ai/langflow@<sha>#subdirectory=src/lfx" lfx-mcp`, and delete it once the change is in a nightly.

