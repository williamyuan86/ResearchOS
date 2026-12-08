# V1 → V2 Change Map

| Capability | V1 | V2 |
|---|---|---|
| Scientific state machine | Yes | Preserved |
| Frozen gates and failure taxonomy | Yes | Preserved |
| Execution state machine | No | Yes |
| Continuous execution contract | No | Yes |
| Long-running process lifecycle | No | PID, logs, timeout, exit sentinel |
| Agent task dispatch contract | No | `ACTION_REQUIRED` with role, sub-skill, brief, completion |
| Automatic resume | No | `run-until-blocked` re-enters after every transition |
| Artifact validation | Markdown validator only | Required files and JSON paths |
| Machine-executable gates | No | Declarative `all`/`any` comparisons |
| Repair loop | Advisory | Bounded, persisted, circuit-broken |
| Context-compaction recovery | Scientific notes | Scientific state + execution ledger + process sentinels |
| Project-specific commands | Not represented | `project-adapter.yaml` |
| Duplicate attempt output prevention | Advisory | Enforced by attempt registry |

V2 still depends on an active agent runtime for implementation and scientific-adjudication actions. The Python controller fully automates command, monitoring, validation, and gate steps; the skill instructs capable runtimes to complete agent actions and immediately resume instead of asking the user to continue.
