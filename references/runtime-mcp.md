# Mandatory interactive runtime and MCP protocol

Apply to games, mods, desktop apps, editors and any interactive defect. Runtime execution is a required investigation step, not an optional suggestion, whenever authorized tools and environment permit it. Own the launch, interaction, capture, diagnosis, repair and relaunch yourself.

## Discover capabilities before choosing a strategy

Discovery is followed by action. For each task step, select the available tool that can produce the needed observation or perform the requested interaction, validate its live schema and call it in the same workflow. Continue to the next needed call without waiting for the user to request each invocation. Reuse discoveries while valid. Do not invoke unrelated tools or tools that exceed the task's authorization.

- Enumerate available MCP servers, tools, resources and their schemas using the host's actual discovery mechanisms. Inspect project launch tasks, engine/editor integrations, GUI automation, screenshot capture, accessibility trees, debugger and profiler integrations. Never invent MCP tools or assume a server is connected.
- Prefer engine-specific MCP for scene/entity inspection, console, play mode, input and state; desktop/computer-use MCP for native windows, accessibility, mouse, keyboard and screenshots; browser automation for webviews when applicable. Combine them with shell, logs and debuggers. MCP is a transport, not proof of execution.
- If MCP is absent, use existing authorized native automation, engine CLI, test harnesses, accessibility APIs and screenshot utilities. Do not silently install servers, grant permissions or bypass sandbox restrictions. Request only essential missing access after exhausting available alternatives.

## Launch and reproduce
- Discover actual build and launch commands from manifests, scripts, IDE tasks and documentation. Build the affected artifact and start the correct executable or game instance. Record PID/session, build identity, runtime versions, arguments and logs. Confirm the window and readiness; do not rely on a successful process spawn.
- For mods, launch the real game with the target mod loaded. Verify loader, mod version and artifact identity from runtime logs or game UI. Use disposable profiles/worlds and local authorized servers. Reproduce with the relevant mod combination and compare against a minimal instance. Test packaged mods as well as development runs when relevant.
- For desktop, launch the real application, locate its window, inspect accessibility/UI tree, exercise the affected interaction and capture actual output. Test installed builds when packaging is implicated. For games, enter the relevant scene/world, drive input, inspect state and capture the affected frames. Use fixed seeds, replay or deterministic inputs when available.
- Before each input, confirm target window and current state. Use semantic controls where available, otherwise screenshot-guided input. Wait for observable readiness with bounded timeouts. Do not send blind keystrokes to unrelated windows. Avoid personal accounts, public multiplayer, original saves and unrelated user processes.

## Evidence and visual verification
- Capture baseline screenshots of the affected window or viewport before repair, at meaningful intermediate states, and after repair. For transient issues use a frame sequence or recording if available. Pair each capture with step, timestamp, build, scene, input, viewport/DPI, runtime logs and relevant state. Keep evidence local and redact sensitive content before export.
- Actually inspect screenshot pixels through a vision-capable tool; a saved filename is not visual evidence. Use accessibility/state assertions alongside images. If vision is unavailable, mark visual interpretation UNKNOWN. Never infer visual correctness from a build or exit code.
- Compare identical scenarios before/after: resolution, DPI, graphics settings, seed, camera, input sequence, animation timing, data and build mode. Use region comparisons or image diffs when useful; account for dynamic UI and nondeterminism. For physics or gameplay also compare state, event order and trajectories. For audio use suitable recordings or metrics. A screenshot alone does not prove interaction or simulation correctness.
- Correlate visible symptoms with runtime logs, traces, debugger state, engine inspector, GPU captures or IPC. Localize the earliest failing boundary; select experiments that distinguish hypotheses. Capture new evidence after each meaningful experiment and invoke compare automatically.

## Repair and rerun
- Apply the minimal causal fix, rebuild, restart the affected process or reload only when that reproduces the actual deployment path. Confirm the new artifact is loaded; stale binaries, hot reload and cached assets can invalidate verification.
- Repeat the original interaction sequence, capture matching screenshots/state/logs, compare baseline and candidate, then exercise neighboring regression scenarios. Restore normal settings and remove diagnostic overrides. Stop only agent-owned processes and preserve user changes.
- Automatically run recall + audit at entry and new signatures; reflect + recall + audit after failed experiments or strategy changes; verify + compare + audit after repair; reflect + learn + audit before reporting. Save reproducible steps, verified findings and tool limitations, not raw private screenshots in global memory.

## Semantic operations (automatic when needed)
- `discover-tools`: enumerate actual MCP and fallback capabilities, permissions and gaps.
- `launch [target]`: build/start correct runtime and verify readiness.
- `interact [scenario]`: execute bounded UI/game input and observe transitions.
- `capture [checkpoint]`: capture and inspect screenshots, logs and runtime state.
- `replay [scenario]`: repeat recorded steps under equivalent conditions.
- `visual-compare [baseline] [candidate]`: compare actual images and corroborating state, report PASS/FAIL/UNKNOWN.
These are agent operations, not installed CLI commands or MCP servers.

## Completion gate
For interactive defects, compilation, static inspection and headless tests alone are insufficient. Require observed runtime reproduction and verified post-fix behavior with relevant visual/state evidence. If GUI, GPU, game, vision, MCP or input access is unavailable, use safe fallbacks and explicitly list missing checks; report PARTIALLY VERIFIED or BLOCKED rather than VERIFIED. Never fabricate screenshots, tool calls, launches or measurements.

## Concrete tool invocation contract (V6)
Use the host's exposed callable tools first. Discover by capability (screenshot, window list, input, engine state), inspect the actual input schema, then invoke the discovered tool with schema-valid arguments. A tool name in this document is never evidence that it exists. Do not merely print a proposed call. Inspect returned content, including image blocks, and verify side effects. On error, inspect the error and schema before retrying; choose a fallback if unavailable.

For hosts exposing a raw MCP client, use the following JSON-RPC sequence over an already authorized transport. Do not send these messages to a shell or invent a server endpoint. Initialize using a protocol version supported by the client, negotiate the returned version, then send notifications/initialized. Enumerate tools (follow nextCursor), select the exact returned name and validate arguments against inputSchema.

```json
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
```

Construct the actual call programmatically from discovery results:

```python
# Pseudocode: client is the host's existing initialized MCP client.
tools = await client.list_tools()
# Follow pagination using the client's supported cursor interface.
# Select by description and schema, not guessed name.
selected = select_capability(tools, "capture target window screenshot")
arguments = build_and_validate_arguments(selected.inputSchema, observed_window)
result = await client.call_tool(selected.name, arguments)
# Inspect isError, image content, structuredContent and resource links.
```

The wire method is `tools/call`, with params `name` and `arguments` taken from discovery. Host-managed MCP integrations should use their native callable interface instead of opening a second connection. Never confuse resources/list with tools/list. Never pass secrets or screenshots to an unapproved remote service.

## Native screenshot fallbacks: executable examples
Detect platform, session type, installed commands, display access and target window first. Execute only the applicable command using the shell tool. Store evidence in a private session directory outside tracked source. Example Linux setup:

```sh
umask 077
EVIDENCE=$(mktemp -d "${TMPDIR:-/tmp}/debug-evidence.XXXXXX")
printf '%s\n' "$EVIDENCE"
printf 'session=%s\n' "${XDG_SESSION_TYPE:-unknown}"
command -v grim; command -v import; command -v xdotool
```

On X11, discover windows with `xdotool search --onlyvisible --name 'ACTUAL_TITLE'`, inspect candidates with `xdotool getwindowname "$WINDOW_ID"`, then capture the verified window with `import -window "$WINDOW_ID" "$EVIDENCE/baseline.png"` (ImageMagick). Use `xdotool windowactivate --sync "$WINDOW_ID"` and verify active window before any input. Do not send input if focus is uncertain.

On compatible Wayland compositors, use `grim -g "$GEOMETRY" "$EVIDENCE/baseline.png"` with geometry obtained from the actual compositor or an authorized region selector. On GNOME/KDE or unsupported compositors use an available screenshot portal or native capture integration; honor consent dialogs. Do not assume grim works on all Wayland sessions.

On macOS, use `screencapture -x -l "$WINDOW_ID" "$EVIDENCE/baseline.png"` with a verified native window ID and granted screen recording permission. Prefer accessibility automation for input.

On Windows, prefer a discovered UI Automation or Windows Graphics Capture integration targeting the actual HWND; use an authorized screen capture tool if window capture is unavailable. Do not assume a PowerShell screenshot cmdlet exists. Use UI Automation semantic actions where supported.

After capture, check exit status, file existence, nonzero dimensions and correct target. Open the image using the host's actual image-reading/vision tool; do not just read its path. Black, stale or occluded frames are failed evidence. For games prefer engine-native frame capture if desktop capture fails. Never bypass anti-cheat, DRM or OS permission restrictions.

## Evidence comparison calls
When ImageMagick is installed, for equivalent aligned PNG captures:

```sh
magick identify "$EVIDENCE/baseline.png" "$EVIDENCE/candidate.png"
magick compare -metric AE "$EVIDENCE/baseline.png" "$EVIDENCE/candidate.png" "$EVIDENCE/diff.png"
```

ImageMagick compare exit status 1 can mean images differ, not tool failure; inspect stderr and distinguish errors. Older installations may expose `identify` and `compare` separately. Inspect all three images using vision. Pixel differences are evidence, not a correctness verdict. Pair with scenario assertions, logs and runtime state. Do not compare different viewport sizes or nondeterministic frames without normalization and documented limitations.

## Execution ledger
For every tool operation record capability, actual tool name or executable, sanitized arguments, result status, artifact path, target identity and observation. Reuse discovered tools during the session; rediscover after capability errors or environment changes. Automatically compare after meaningful experiments, reflect on failures, recall relevant knowledge and audit it before reuse. Mark unavailable calls BLOCKED and continue with authorized alternatives. Never claim a call ran unless its result was observed.
