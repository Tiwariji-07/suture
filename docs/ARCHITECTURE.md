# Architecture

Suture is one native process with one window. It starts agent CLIs as child processes, reads their event streams and draws the result.

## Packages

| Folder | Package | Job | May depend on |
|---|---|---|---|
| `app/` | `suture` | The window: sidebar, chat column, composer, panels, theme. Owns the `Runner` loop and all app state. | every package below |
| `pkg/model/` | `suture.model` | Threads, messages, tool calls, `AgentEvent` and the reducer `Thread.apply`. Pure. | nothing |
| `pkg/agent/` | `suture.agent` | Drivers that start Claude Code and Codex, and translate their wire formats into `AgentEvent`. | `suture.model` |
| `pkg/mdview/` | `suture.mdview` | Draws Markdown into a `ui.View`: headings, lists, inline styles, links, code blocks with colors. | none of ours |
| `pkg/turns/` | `suture.turns` | The thread and turn rules, ported from T3 Code: what a send, a stop, an approval answer and an agent event do in each thread state. Pure. | `suture.model` |
| `pkg/store/` | `suture.store` | Saves and loads threads. | `suture.model` |
| `pkg/gitx/` | `suture.gitx` | Git worktrees for threads, and unified diff text parsed into hunks and lines. | none of ours |
| `pkg/diffview/` | `suture.diffview` | Draws a parsed diff into a `ui.View`. | `suture.gitx` |
| `pkg/termview/` | `suture.termview` | A terminal panel on `pkg/pty`, `pkg/vt` and `pkg/ui/terminal`. | none of ours |

Small command-line and demo programs live under `tools/`, one workspace member each.

Dependencies point down the table only. The packages under `pkg/` know nothing about `app/`.

## The event contract

`pkg/model/model.blood` is the contract between the drivers and the window. A driver never touches a `Thread`. It produces `AgentEvent` values, and the window passes each one to `Thread.apply`.

One turn looks like this:

1. The user sends a prompt. The window calls `Thread.push_user`, then asks the driver to start a turn.
2. The driver starts the CLI, or writes to its stdin, and returns the file descriptor of the CLI's stdout.
3. The window registers that descriptor with `Shell.fd(fd, msg)`.
4. When the descriptor has data, the loop delivers `msg`. The window asks the driver to read what is ready. The driver returns zero or more `AgentEvent` values, and holds any partial line until the rest arrives.
5. The window applies each event and redraws.
6. `ApprovalRequested` stops the turn until the user answers. The window passes the answer to the driver, which writes it to the CLI.
7. `TurnCompleted` or `Failed` ends the turn.

## The turn rules

`pkg/turns` decides, and the window acts. The window gives it a thread and a command (send, stop, answer an approval) or an agent event. It returns the changed thread and a list of effects, for example "start a turn with this prompt", "write this answer", "interrupt", "close the driver" and "save the thread". The window runs each effect with the driver and the store. The rules never touch a process, a file or the clock.

These rules are a port of the thread and turn logic of T3 Code, with T3 Code's own test cases as the check.

## The driver interface

A driver is a value that the window owns, one for each running thread. Every driver has these operations, with the same names and meanings:

- `start(provider, cwd, model, session_id, prompt)` starts a turn and returns the driver, or fails.
- `fd()` gives the descriptor to watch.
- `drain()` reads what is ready without blocking and returns the events.
- `answer(request_id, allow)` answers an approval request.
- `interrupt()` stops the current turn.
- `close()` ends the child process and releases the descriptors.

A second implementation, the fake driver, replays a recorded stream from a file with no child process. The window uses it for tests, screenshots and demo mode.

## Panels

The window draws replies with `suture.mdview`, one `Document` for each text part. A document that is out of view draws as an empty box of its known height. Each thread has its own terminal from `suture.termview`, which starts the first time the user shows the panel for that thread. The Changes panel shows the diff of the thread's folder with `suture.diffview`.

## Look

The target is the look of T3 Code: its layout, colors, spacing, radii and fonts, in a dark theme and a light theme. All visual constants live in one file, `app/theme.blood`. Every other file reads them from there.

## Out of scope

Phone and remote access, the browser preview, pull request links, issue trackers and scheduled tasks.
