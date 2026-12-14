# Langflow plugins for coding agents

Connect Claude Code, Codex, Gemini CLI, or IBM Bob to your Langflow server. The agent can then build, run, and debug flows from your terminal or IDE. Flows it creates appear in the Langflow UI.

Each plugin starts the [`lfx-mcp`](https://docs.langflow.org/lfx-mcp) server on your machine with `uvx`. The server calls your Langflow server's REST API with your Langflow API key.

## Prerequisites

- A running Langflow server, and its address, for example `http://localhost:7860`.
- A Langflow API key. In Langflow, go to **Settings** > **Langflow API Keys** and create one.
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/), which provides `uvx`.

The first start downloads `lfx` and its dependencies, about 750 MB, and takes about 20 seconds. Some agents stop waiting for an MCP server after 10 seconds, so download it once before you install the plugin:

```bash
uvx --from lfx==1.14.0 python -c "import lfx"
```

Later starts take about 2 seconds.

## Install

### Claude Code

```bash
claude plugin marketplace add langflow-ai/langflow-agent-plugins
claude plugin install langflow@langflow
```

Claude Code asks for the server URL and the API key when it enables the plugin. It stores the key in its credential store, not in a settings file. To change the values later, run `/plugin configure langflow`.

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

2. Add the plugin:

    ```bash
    codex plugin marketplace add langflow-ai/langflow-agent-plugins
    codex plugin add langflow@langflow
    ```

Codex passes only those two variables from its environment to the server, so the key is in no file. Codex asks you to approve each Langflow tool call. To approve them without asking, add this to `~/.codex/config.toml`:

```toml
[plugins."langflow@langflow".mcp_servers.langflow]
default_tools_approval_mode = "approve"
```

### Gemini CLI

```bash
gemini extensions install https://github.com/langflow-ai/langflow-agent-plugins
```

Gemini CLI asks for the server URL and the API key during the install. It stores the key in the system keychain. To change the values later, run `gemini extensions config langflow`.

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

2. Set `LANGFLOW_SERVER_URL` and `LANGFLOW_API_KEY` as user environment variables, then restart Bob. The plugin's `mcp.json` reads them with `${env:LANGFLOW_SERVER_URL}` and `${env:LANGFLOW_API_KEY}`, so the key is in no file.

    - Windows: `setx LANGFLOW_SERVER_URL http://localhost:7860` and `setx LANGFLOW_API_KEY <your-langflow-api-key>`.
    - macOS: start Bob from a terminal where both variables are exported, for example with `open -a "IBM Bob"`.

To update, pull the clone and copy the files again.

## Check the connection

Ask the agent: "List my Langflow flows." It calls `list_flows` and shows the flows from your server.

If the agent reports an authentication error, check the API key. If it cannot connect, check the server URL and that Langflow is running.

## Data and telemetry

The plugins send your prompts to your agent's model provider, as any agent conversation does. Tool calls go only to your Langflow server.

`lfx-mcp` reports each tool call's name, success, duration, and error type to Langflow's usage telemetry. It never sends tool arguments or results. To turn this off, set `DO_NOT_TRACK=true` in the server's environment.

## License

MIT. See [LICENSE](LICENSE).
