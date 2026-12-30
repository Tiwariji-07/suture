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
7. Before the program exits, call `suture.agent.settle(ms)`. `close()` returns at once,
   and a thread of the program ends the child process after it. `settle` waits for that
   work, and kills each process that is still there after `ms`.

`close()` ends the whole process group of the child, not only the child. A command such as
`npx` starts `npm exec`, which starts `node`, which can start a native program, and all of
them are in the group of the child. Claude Code and Codex end by themselves when their
input closes, and they get two seconds to save a complete turn. An ACP agent does not end
at the end of its input, so its group gets a stop signal 200 ms after `close()`. A turn
that is not complete gets the stop signal at once. A group that is still there after two
seconds is killed.

## Agents that speak ACP

The Agent Client Protocol (ACP) is JSON-RPC 2.0 on the stdin and stdout of an agent
process, one message for each line. The specification is at
https://agentclientprotocol.com. The third driver is an ACP client, so each agent that
speaks ACP runs behind the same calls as Claude Code and Codex.

1. Call `suture.agent.start_acp(command, cwd, session_id, prompt)`. `command` is a
   `Command { program, args }`. The program and each argument are separate values, and no
   shell reads them. A program name with no `/` is looked up on the PATH. A command has at
   most 30 arguments.
2. The driver sends `initialize` with protocol version 1. It declares no file system
   ability and no terminal ability, so the agent uses its own tools. It then loads the
   session with `session/load` when `session_id` is not empty and the agent said that it
   can, and starts one with `session/new` in all other cases. The agent replays a loaded
   session, and the driver drops that replay. Then it sends the prompt.
3. The first event is `SessionLoad { supported }`: what the agent said about
   `loadSession`. `SessionStarted` follows. When its id is not the id that you gave, the
   agent started a new session.
4. `session/update` notices become events. Agent text is `TextDelta`, thought text is
   `ThinkingDelta`, and a tool call is `ToolStarted` and `ToolUpdated`. An agent can
   report a call two times, first with no input: the second `ToolStarted` has the same id,
   and the reducer replaces the card. A plan is one card with the name `Plan`.
5. `session/request_permission` becomes `ApprovalRequested`. Allow sends the option of
   the kind `allow_once`, and Deny sends `reject_once`. The driver never sends
   `allow_always`. For Allow with no `allow_once` option it answers `cancelled`, which
   runs nothing. For Deny with no `reject_once` option it sends `reject_always`, and
   `cancelled` when the agent has neither.
6. `interrupt()` sends the notice `session/cancel` and answers each open permission
   request with `cancelled`. The turn ends when the agent answers the prompt, and the
   process stays. Before the prompt is sent, `interrupt()` stops the process as it does
   for the other drivers.
7. After the turn, `driver.reusable()` is true when the process can take the next
   prompt in the same session. Keep the driver and call `driver.prompt(text)` for the
   next turn, or call `close()`. An agent that cannot load a session has its session only
   in its process, so the session ends with `close()`.

No call of this package starts an agent to learn what it can do. `known_on_path()` looks
for program files only. An agent starts with `start_acp`, for a prompt of the user.

A request of the agent for a method that the client does not have, for example
`fs/read_text_file`, gets the JSON-RPC error -32601, "Method not found". An agent that
answers with the error -32000 needs a sign-in. The driver starts no sign-in. It gives one
`Failed` event that tells the user to sign in with the program of the agent.

The text of an agent is not trusted. The driver drops a line that is no JSON object, a
notice or an update that it does not know, and a field of the wrong type. A line of more
than 16 MiB is dropped up to its end. A title has at most 200 bytes, and the output of a
tool at most 200,000 bytes.

`registry_agents()` lists the agents of the ACP registry that a person installs as a
program with a known name, and `npm_adapters()` lists the npm package that puts ACP in
front of Claude Code. `known_on_path()` gives the ones that this computer can start. The
Codex adapter `@zed-industries/codex-acp` is not a built-in agent: on macOS each start of
it shows a keychain password dialog. A person can add it in `agents.json`.

Tool cards have short names of one kind for both CLIs. A Codex command is
`Bash`, a file change is `Edit` or `Write`, an image view is `Read`, and the
other Codex tools are `MCP`, `Tool`, `Agent` and `WebSearch`. The name of an ACP tool card
comes from the kind of the call: `Read`, `Edit` or `Write`, `Delete`, `Move`, `Search`,
`Bash`, `Think`, `Fetch`, `Mode` and `Tool`.

The detail of an approval request is text for a person: the command, the change to the
files as a diff, or the input as `key: value` lines. The JSON text of the input stays in
the tool card.

## Replay

Call `suture.agent.fake(path, interval_ms)` with a Claude stream, a Codex app-server
recording or an ACP recording. The file contains one incoming JSON object per line.
The driver reads the file at startup. A zero interval replays up to the next
approval or terminal event in one wake. A positive interval plays one line
per wake. No child process runs. Use the matching recording to show the
result of a decision. Answering cannot change the recorded assistant text.

The files in `testdata/` are short extracts from real runs. A name that starts with
`acp-` is a recording of an ACP agent: `acp-claude-` through the npm package
`@zed-industries/claude-code-acp`, and `acp-codex-` through `@zed-industries/codex-acp`. They omit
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

For an ACP agent, give the start command after `--`:

```sh
build/probe acp /tmp/work "Create hi.txt that contains the word hi" --allow -- npx -y @zed-industries/claude-code-acp@0.16.2
build/probe acp /tmp/work "Which file did you create?" --resume ID -- npx -y @zed-industries/claude-code-acp@0.16.2
```

`--cancel` stops the turn at its first text or tool event. `--then PROMPT` sends a second
prompt to the same process after the first turn.
