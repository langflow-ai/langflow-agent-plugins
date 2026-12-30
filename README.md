# Langflow plugins for coding agents

> **QA build.** This `qa-17228` branch runs `lfx` from Langflow pull request #17228 (commit `9fc79476d8`), so QA can test its fixes before they reach a nightly. Install it by ref: `langflow-ai/langflow-agent-plugins#qa-17228` in Claude Code, `--ref qa-17228` in Codex and Gemini CLI, `git clone -b qa-17228` for Bob. Users install `main`.

Connect Claude Code, Codex, Gemini CLI, or IBM Bob to your Langflow server. The agent can then build, run, and debug flows from your terminal or IDE. Flows it creates appear in the Langflow UI.

Each plugin starts the [`lfx-mcp`](https://docs.langflow.org/lfx-mcp) server on your machine with `uvx`. The server calls your Langflow server's REST API with your Langflow API key.

## Prerequisites

- A running Langflow server, and its address, for example `http://localhost:7860`. For a server on another machine, use an `https://` address: the plugin sends the API key with every request.
- A Langflow API key. In Langflow, go to **Settings** > **Langflow API Keys** and create one.
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/), which provides `uvx`.

Each plugin pins the `lfx` version it runs, so every install uses a tested server; a new plugin release bumps the pin. The workspace tools (projects, versions, traces, files, schedules, evals, API keys) need `lfx` 1.15.0 or later.

The first start downloads `lfx` and its dependencies, about 700 MB, which can take longer on a slow network than some agents wait for an MCP server. Download it once before you install the plugin:

```bash
uvx --prerelease=allow --from "git+https://github.com/langflow-ai/langflow@9fc79476d876efec4f0ac172771a85cf286cf20e#subdirectory=src/lfx" python -c "import lfx"
```

Later starts take about 2 seconds.

## Install

If you already added a `langflow` MCP server by hand, for example from **Settings** > **Langflow MCP Client** in Langflow, remove it first, so the agent sees one Langflow server: `claude mcp remove langflow -s user` in Claude Code, `gemini mcp remove langflow` in Gemini CLI, the `[mcp_servers.langflow]` table in `~/.codex/config.toml` for Codex, and the `langflow` entry in `~/.bob/settings/mcp.json` for Bob.

### Claude Code

```bash
claude plugin marketplace add langflow-ai/langflow-agent-plugins
claude plugin install langflow@langflow
```

Then start a Claude Code session and run `/plugin configure langflow@langflow` to enter the server URL, the API key, and optionally the tool groups. Installing from the shell does not ask for them; the `/plugin` menu does. Claude Code stores the key in its credential store, not in a settings file. In a script, pipe the values as JSON instead: `claude plugin configure langflow@langflow --values-stdin`.

### Codex

1. Set the server URL and the API key in the environment that starts Codex.

    macOS and Linux:

    ```bash
    export LANGFLOW_SERVER_URL=http://localhost:7860
    export LANGFLOW_API_KEY=<your-langflow-api-key>
    ```

    Windows PowerShell:

    ```powershell
    $env:LANGFLOW_SERVER_URL = "http://localhost:7860"
    $env:LANGFLOW_API_KEY = "<your-langflow-api-key>"
    ```

2. Keep the key out of Codex's shell. Codex saves the variables exported in your shell to a file in `~/.codex/shell_snapshots/` and passes them to the commands it runs, so add this to `~/.codex/config.toml`:

    ```toml
    [shell_environment_policy]
    exclude = ["LANGFLOW_API_KEY"]
    ```

    The Langflow server still receives the key: Codex passes only the variables the plugin lists to it, which are these two, plus `LANGFLOW_MCP_TOOLSETS` and `DO_NOT_TRACK` when you set them.

3. Add the plugin:

    ```bash
    codex plugin marketplace add langflow-ai/langflow-agent-plugins
    codex plugin add langflow@langflow
    ```

Codex asks you every time before the tools that delete or overwrite your work, `delete_flow`, `remove_component`, `disconnect_components`, `update_flow_from_spec`, and `restore_flow_version`, and before `create_api_key`. For the other tools, it follows their hints: it runs the tools that read, add, or edit without asking, and asks before the tools that run a flow, reach outside Langflow, or save a version, such as `run_flow`, `create_flow_from_spec`, and `batch`. If your Codex config sets `approvals_reviewer = "auto_review"`, Codex's automatic reviewer answers these requests instead of you. To run the other tools without asking, add this to `~/.codex/config.toml`; the six tools above still ask:

```toml
[plugins."langflow@langflow".mcp_servers.langflow]
default_tools_approval_mode = "approve"
```

### Gemini CLI

```bash
gemini extensions install https://github.com/langflow-ai/langflow-agent-plugins --ref main
```

`--ref main` installs the same version as the other agents. Without it, Gemini CLI installs the newest stable GitHub release, which can be older.

Gemini CLI asks for the server URL, the API key, and the tool groups during the install; answer `default` for the tool groups (left empty, Gemini CLI reports a missing setting). It stores the key in the system keychain. To change the values later, run `gemini extensions config langflow`.

### IBM Bob

Bob 2.3.0 or later loads plugins from `~/.bob/plugins/`. Bob has no install-by-link command, so install from a clone.

1. Clone this repository and copy the Bob files.

    macOS and Linux:

    ```bash
    git clone https://github.com/langflow-ai/langflow-agent-plugins
    mkdir -p ~/.bob/plugins/langflow
    cp langflow-agent-plugins/bob/mcp.json ~/.bob/plugins/langflow/
    cp -R langflow-agent-plugins/skills ~/.bob/plugins/langflow/
    ```

    Windows PowerShell:

    ```powershell
    git clone https://github.com/langflow-ai/langflow-agent-plugins
    New-Item -ItemType Directory -Force "$HOME\.bob\plugins\langflow"
    Copy-Item langflow-agent-plugins\bob\mcp.json "$HOME\.bob\plugins\langflow\"
    Copy-Item -Recurse langflow-agent-plugins\skills "$HOME\.bob\plugins\langflow\"
    ```

2. Set `LANGFLOW_SERVER_URL` and `LANGFLOW_API_KEY` as user environment variables, then restart Bob. The plugin's `mcp.json` reads them with `${env:LANGFLOW_SERVER_URL}` and `${env:LANGFLOW_API_KEY}`, so the key is not written in the plugin's files.

    - Windows: `setx LANGFLOW_SERVER_URL http://localhost:7860` and `setx LANGFLOW_API_KEY <your-langflow-api-key>`.
    - macOS: quit Bob, then start it from a terminal where both variables are exported, for example with `open -a "IBM Bob"`. If Bob is already running, `open` only brings it to the front and the variables do not reach it.

To check the install, open Bob's **Settings**: the `langflow` server is listed under **MCP** and the `langflow` skill under **Skills**. The **Plugins** page lists only plugins from Bob's catalog, so it does not show this one.

To update, pull the clone and copy the files again.

## Langflow server versions

The plugin works with Langflow 1.14 and later. Against a 1.14 server, `get_open_flows` and `open_page` tell the agent that the server cannot do it; every other tool works. Seeing agent edits live on the canvas and opening pages from the agent need Langflow 1.15.

## Choose the tool groups

From `lfx` 1.15.0, the server loads only the tool groups you choose, so the agent sees fewer tools and picks the right one more often. Set `LANGFLOW_MCP_TOOLSETS` to one of these values:

| Value | Tools |
|---|---|
| `default` (or empty) | Building and running flows, plus projects, versions, run traces, models, variable names, and the security scan |
| `all` | Everything, including files, knowledge bases, schedules, evaluations, and API keys |
| `read` | Only the tools that change nothing |
| A list, such as `builder,core,data` | The groups you name: `builder`, `core`, `data`, `automation`, `evals`, `access` |

Claude Code and Gemini CLI ask for it as a plugin setting. For Codex, set the variable in the environment that starts Codex. For Bob, add it to the `env` block of `~/.bob/plugins/langflow/mcp.json`. With `lfx` 1.14, the server ignores it and loads all its tools.

## Check the connection

Ask the agent: "List my Langflow flows." It calls `list_flows` and shows the flows from your server. This works with the `default`, `all`, and `read` tool groups. If you load only groups that leave out `list_flows`, such as `data`, ask for something those groups serve instead, such as "List my Langflow files", which calls `list_files`.

If the agent reports an authentication error, check the API key. If it cannot connect, check the server URL and that Langflow is running.

## Data and telemetry

The plugins send your prompts to your agent's model provider, as any agent conversation does. Tool calls run against your Langflow server only, and `uvx` downloads `lfx` from PyPI.

`lfx-mcp` reports each tool call's name, success, duration, and error type to Langflow's usage telemetry. It never sends tool arguments or results. To turn this off, set `DO_NOT_TRACK=true` in the environment that starts your agent. For Bob, add `"DO_NOT_TRACK": "true"` to the `env` block of `~/.bob/plugins/langflow/mcp.json` instead.

## Contributing and security

This repository does not accept pull requests from outside the Langflow team. Report bugs and ideas in the [Langflow repository](https://github.com/langflow-ai/langflow/issues), and security issues as [SECURITY.md](SECURITY.md) describes. Each version's changes are in [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
