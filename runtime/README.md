# Executable MCP runtime
Prefer host-native MCP tools when exposed. Otherwise use this client for explicitly authorized local stdio servers. Never launch an untrusted server or bypass host permissions. Do not copy credentials into configuration or knowledge. Install dependencies in a dedicated virtual environment with approval when needed.

Configuration JSON: `{"servers":{"gui":{"command":"/absolute/path/to/approved-server","args":[]}}}`. Replace the placeholder with an actual installed server. Only a local test server is bundled.

```
python -m venv .venv
.venv/bin/pip install -r runtime/requirements.txt
.venv/bin/python runtime/debug_runtime.py --config /path/to/config.json --server gui list
.venv/bin/python runtime/debug_runtime.py --config /path/to/config.json --server gui call ACTUAL_TOOL_NAME '{"actual_argument":"value"}'
.venv/bin/python runtime/debug_runtime.py stats
```
Use exact discovered schemas. Inspect returned images using the host image viewer. Capture baseline and candidate under equivalent conditions. Calls open independent sessions; use host-native tools for stateful workflows requiring persistent connections. Tool output may contain sensitive information: keep artifacts local, sanitize before export. The ledger stores timing and success metadata, not arguments or tool output. Stats cover this runtime only; retain the skill's separate diagnostic and knowledge audit records. Timeout is not proof that a side effect did not occur; inspect state before retrying. HTTP transports are not implemented.

## Offline installation and diagnostics

The bundled wheels support standard CPython 3.14 on Linux x86-64 with glibc 2.34 or newer. From the repository root, run these commands with Python and venv installed.

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install --no-index --find-links runtime/wheels -r runtime/requirements.txt
.venv/bin/python -m pip check
.venv/bin/python runtime/debug_runtime.py doctor
.venv/bin/python runtime/debug_runtime.py --limit 10 history
.venv/bin/python runtime/debug_runtime.py --server gui --failed history
.venv/bin/python runtime/debug_runtime.py --server gui stats
```

Doctor checks imports and prints package versions without starting a server. It exits with code 1 if an import fails. History shows the last 20 matching records by default, oldest first. Both history and stats support --server and --failed and work without MCP installed.

## Local test server

Run from the repository root after installing the dependencies. The bundled stdio demo exposes only echo and fail. The latter deliberately returns a tool error with client exit code 1. Use dummy data.

```sh
.venv/bin/python runtime/debug_runtime.py --config runtime/demo.json --server demo list
.venv/bin/python runtime/debug_runtime.py --config runtime/demo.json --server demo call echo '{"value":"hello"}'
.venv/bin/python runtime/debug_runtime.py --config runtime/demo.json --server demo call fail
.venv/bin/python -m unittest runtime/test_debug_runtime.py
```
