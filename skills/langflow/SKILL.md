---
name: langflow
description: Build, run, and debug Langflow flows through the langflow MCP server. Use when the user asks to create a flow, add or connect components, run or test a flow, or work with a Langflow server.
---

# Langflow

The `langflow` MCP server talks to the user's Langflow server through its REST API. Flows you create appear in the Langflow UI, and the user can open them there.

## Build a flow

1. Find components with `search_component_types`. Call `describe_component_type` before you use a type: it lists the inputs, outputs, and fields.
2. Create the whole flow in one call with `create_flow_from_spec`. For small edits to an existing flow, use `add_component`, `configure_component`, and `connect_components`.
3. Check the flow with `validate_flow`, then `build_flow`.
4. Run it with `run_flow`, and read each step with `get_build_results` or `get_component_output`.

Use `batch` to send several actions in one call. Refer to an earlier action's result with `$N.field`.

## Rules

- Connections are type-safe. An output's types must overlap with the target input's `input_types`.
- An output named `component_as_tool` turns a component into a tool for an Agent component.
- Do not put secrets in component fields. Ask the user to store an API key as a global variable in Langflow. Then call `list_variable_names` and set the field with `configure_component` and `use_variable`. If those are not available, ask the user to pick the variable for that field in the Langflow UI.
- `delete_flow`, `remove_component`, `disconnect_components`, `update_flow_from_spec`, and `restore_flow_version` change or remove the user's work. Confirm with the user before you call them.
- If a call fails with an authentication error, tell the user to check `LANGFLOW_API_KEY` and `LANGFLOW_SERVER_URL`. Do not retry with other credentials.
