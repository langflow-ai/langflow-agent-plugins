# Releasing

Each plugin pins the `lfx` version that `uvx` runs. Bump the pin when a Langflow release ships a new `lfx`.

1. Replace `lfx==<old>` with `lfx==<new>` in these files:
    - `.claude-plugin/plugin.json`
    - `.mcp.json`
    - `gemini-extension.json`
    - `bob/mcp.json`
    - `README.md` (the download command)
2. Set the same new plugin version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `gemini-extension.json`. Claude Code keeps users on the old version until this changes.
3. Check that no old pin is left: `git grep -n "lfx=="`.
4. Run `claude plugin validate . --strict` and `gemini extensions validate .`.
5. Install the plugin in each agent from your branch and ask it to list your flows.
6. Tag the release `v<plugin-version>`.

Starting with `lfx==1.15.0`, the server reads `LANGFLOW_MCP_TOOLSETS` to choose its tool groups. Claude Code and Gemini CLI take it as a plugin setting (`userConfig.toolsets`, and the `LANGFLOW_MCP_TOOLSETS` setting), Codex passes it through `env_vars` in `.mcp.json`, and Bob users add it to `bob/mcp.json`. CI runs `.github/scripts/check_consistency.py`, which fails when the manifests disagree on the pin or the version.

## Channels

| Channel | Where | `lfx` source | For |
|---|---|---|---|
| Official | `main`, tagged `v<plugin-version>` | A released pin, `lfx==<version>` | Users; the README and the Langflow docs install it |
| Nightly | `nightly` branch | `--prerelease=allow --from lfx@latest`, the newest nightly on PyPI | Testing a Langflow release before it ships |
| Next | `next` branch | A Langflow commit, `git+https://github.com/langflow-ai/langflow@<sha>#subdirectory=src/lfx` | Testing a Langflow change before it reaches a nightly |

Testers install a channel by ref: `langflow-ai/langflow-agent-plugins#nightly` in Claude Code, `--ref nightly` in Codex and Gemini CLI, `git clone -b nightly` for Bob. The channel branches carry their own manifests and version (`<next-version>-nightly.N`, `<next-version>-next.N`); after a change on `main`, merge `main` into them and keep their source and version. Delete `next` once its change is in a nightly.

