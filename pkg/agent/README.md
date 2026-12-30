# Agent drivers on macOS

Add this dependency to the window package.

```blood
Dep { name: "suture.agent", allow_ffi: true, caps: [.Env, .Process, .Fs] }
```

Provide `suture.agent.Native` next to `std.sys.Host` at the program root.
Keep one driver per active turn. Do not clone it. The driver owns OS
descriptors and a process group. Always call `close()` when you remove it.

1. Call `suture.agent.start(provider, cwd, model, session_id, prompt)`. Use
   an absolute working directory. Use empty strings for the default model
   and a new session. To select a binary, call `start_with_bin` with the path
   as the last argument. A nonempty `SUTURE_CLAUDE_BIN` or `SUTURE_CODEX_BIN`
   takes priority over that path and the default command.
2. Register `driver.fd()` with `Shell.fd`. The descriptor is a kqueue.
   It signals stdout, a blocked write that can continue, or a replay timer.
   Call `driver.drain()` on each wake. Give each returned event to the turn
   rules (`suture.turns.step` with `Input.Agent`). An empty batch is valid.
3. For `ApprovalRequested`, show the title and full detail. Call
   `driver.answer(request_id, allow)` once. The next request, if any,
   arrives on another wake. A false return means the id is stale.
4. Call `driver.interrupt()` to stop the turn. The process group gets a stop
   signal. The turn ends when the output of the CLI ends: the next drain
   after that returns a single `Failed` event, and `driver.end()` is
   `.Interrupted`. The driver drops what the CLI writes between the two, so
   the turn gives no other event after `interrupt()`. A process that does
   not end keeps the turn open. Set a time limit, then call `close()`.
5. `driver.end()` says how the turn ended. `.Result` means that the CLI
   reported `TurnCompleted` or `Failed` with its own text. `.Lost` means
   that the process ended, or its stream broke, with no result: the drain
   returns one `Failed` event for it, and the rules take `Input.DriverEnded`
   in its place. `.Open` means that the turn is in progress.
6. When the turn ended, stop watching the descriptor and call
   `driver.close()`. Keep the session id for the next turn.

Tool cards have short names of one kind for both CLIs. A Codex command is
`Bash`, a file change is `Edit` or `Write`, an image view is `Read`, and the
other Codex tools are `MCP`, `Tool`, `Agent` and `WebSearch`.

## Replay

Call `suture.agent.fake(path, interval_ms)` with a Claude stream or Codex
app-server recording. The file contains one incoming JSON object per line.
The driver reads the file at startup. A zero interval replays up to the next
approval or terminal event in one wake. A positive interval plays one line
per wake. No child process runs. Use the matching recording to show the
result of a decision. Answering cannot change the recorded assistant text.

The eight files in `testdata/` are short extracts from real runs. They omit
startup hooks, account data, usage, settings and other unrelated traffic.
Paths and identifiers are replaced. The two edit recordings change
`hello.txt` from `hi` to `hello`.

## Probe

From the workspace root, run these commands to test the descriptor loop.

```sh
blood build probe.main -o build/probe
build/probe fake . pkg/agent/testdata/claude-edit.jsonl --interval-ms 50 --allow
build/probe fake . pkg/agent/testdata/codex-deny.jsonl --deny
```

The probe prints one model event per line. It denies approval requests by
default. With a real CLI, `--allow` accepts every request for this turn.
Use `--resume ID` for the next turn. The session id comes from `SessionStarted`.
