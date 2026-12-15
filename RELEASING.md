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

Starting with `lfx==1.15.0`, the server reads `LANGFLOW_MCP_TOOLSETS` to choose its tool groups. Claude Code and Gemini CLI pass it from the user's environment, and Codex through `env_vars` in `.mcp.json`. For Bob, document a static value in `bob/mcp.json` if users need one.
