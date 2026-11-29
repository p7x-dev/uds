# Executable MCP runtime
Prefer host-native MCP tools when exposed. Otherwise use this client for explicitly authorized local stdio servers. Never launch an untrusted server or bypass host permissions. Do not copy credentials into configuration or knowledge. Install dependencies in a dedicated virtual environment with approval when needed.

Configuration JSON: `{"servers":{"gui":{"command":"/absolute/path/to/approved-server","args":[]}}}`. Replace the placeholder with an actual installed server. No server is bundled.

```
python -m venv .venv
.venv/bin/pip install -r runtime/requirements.txt
.venv/bin/python runtime/debug_runtime.py --config /path/to/config.json --server gui list
.venv/bin/python runtime/debug_runtime.py --config /path/to/config.json --server gui call ACTUAL_TOOL_NAME '{"actual_argument":"value"}'
.venv/bin/python runtime/debug_runtime.py stats
```
Use exact discovered schemas. Inspect returned images using the host image viewer. Capture baseline and candidate under equivalent conditions. Calls open independent sessions; use host-native tools for stateful workflows requiring persistent connections. Tool output may contain sensitive information: keep artifacts local, sanitize before export. The ledger stores timing and success metadata, not arguments or tool output. Stats cover this runtime only; retain the skill's separate diagnostic and knowledge audit records. Timeout is not proof that a side effect did not occur; inspect state before retrying. HTTP transports are not implemented.
