# Goal tracker
Use a separate private state file per debugging session, outside tracked source. Single writer only. No dependencies beyond Python 3. Evidence is agent-supplied, not independently validated; never include secrets. Example (illustrative):

```sh
python goal_runtime.py --state /tmp/debug-session.json init --text 'Restore rendering' --criterion 'Original route renders with guards enabled and regression tests pass'
python goal_runtime.py --state /tmp/debug-session.json add --id reproduce --text 'Reproduce failure' --criterion 'Capture error and baseline'
python goal_runtime.py --state /tmp/debug-session.json add --id isolate --text 'Isolate cause' --criterion 'Causal experiment' --depends reproduce
python goal_runtime.py --state /tmp/debug-session.json next
python goal_runtime.py --state /tmp/debug-session.json set --id reproduce --state-value running
# After real execution, set done with --evidence pointing to actual results.
# Add repair, verification, compare, reflect, learn and audit tasks as appropriate.
# After all tasks are done, use accept --evidence <actual acceptance results>, then complete.
```
Use status to resume. Reopen a task with set --state-value pending; downstream tasks are invalidated. Add tasks to replan; dependencies are immutable and must refer to earlier tasks. This is a local tracker, not a native Codex goal setter or autonomous execution engine.
