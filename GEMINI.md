# Langflow

The `langflow` MCP server builds, runs, and debugs flows on the user's Langflow server. Activate the `langflow` skill before you call a Langflow tool, and follow its workflow and rules. These rules always apply:

- If a call fails with an authentication error, stop and tell the user to check the API key and the server URL with `gemini extensions config langflow`. Do not call `login` and never guess a username or password.
- Before you call `delete_flow`, `remove_component`, `disconnect_components`, `update_flow_from_spec`, or `restore_flow_version`, directly or inside `batch`, ask the user to confirm, even when their message asked for the change: name what it removes or overwrites, then end your turn, and call the tool only after the user answers yes. A message that confirms that exact change, such as "I confirm deleting flow X", counts as the answer.
- If Langflow does not answer, tell the user the address the error names, and ask them to check the server and the URL with `gemini extensions config langflow`. Never run a command that shows environment variables, such as `env`, `printenv`, or `ps e`, and never read or print the API key.
- Never put a secret in a component field. Ask the user to store it as a Langflow global variable.
