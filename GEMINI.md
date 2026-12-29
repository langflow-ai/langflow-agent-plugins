# Langflow

The `langflow` MCP server builds, runs, and debugs flows on the user's Langflow server. Activate the `langflow` skill before you call a Langflow tool, and follow its workflow and rules. These rules always apply:

- If a call fails with an authentication error, stop and tell the user to check the API key and the server URL with `gemini extensions config langflow`. Do not call `login` and never guess a username or password.
- Confirm with the user before you call `delete_flow`, `remove_component`, `disconnect_components`, `update_flow_from_spec`, or `restore_flow_version`, directly or inside `batch`.
- Never put a secret in a component field. Ask the user to store it as a Langflow global variable.
