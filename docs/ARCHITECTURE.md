# Architecture

Suture is one native process with one window. It starts agent CLIs as child processes, reads their event streams and draws the result.

## Packages

| Folder | Package | Job | May depend on |
|---|---|---|---|
| `app/` | `suture` | The window: sidebar, chat column, queue, composer, panels, theme. Owns the `Runner` loop and all app state. It gives each user action and each driver event to `suture.turns` and runs the effects. | every package below |
| `pkg/model/` | `suture.model` | Threads, messages, tool calls, the turn state of a thread (`TurnState`: run, queue, outcome), `AgentEvent` and the reducer `Thread.apply`. A thread also holds its project folder and the commit that its changes start from. Pure. | nothing |
| `pkg/agent/` | `suture.agent` | Drivers that start Claude Code, Codex and agents that speak the Agent Client Protocol (ACP), and translate their wire formats into `AgentEvent`. A driver says how its turn ended: with a result, lost, or interrupted. It also has the list of the ACP agents that Suture knows by name. | `suture.model` |
| `pkg/mdview/` | `suture.mdview` | Draws Markdown into a `ui.View`: headings, lists, inline styles, links, code blocks with colors. An option makes a single line break a new line. The caller gives a rule for links, and a link that the rule refuses draws as plain text. | none of ours |
| `pkg/turns/` | `suture.turns` | The thread and turn rules, ported from T3 Code: what a send, a stop, a queue command, an approval answer and an agent event do in each thread state. Pure. | `suture.model` |
| `pkg/store/` | `suture.store` | Saves and loads threads with their turn state, and the settings: theme, selection, provider, projects, terminal height and the delivery choice. Reads the list of ACP agents, `agents.json`. | `suture.model` |
| `pkg/gitx/` | `suture.gitx` | Git worktrees for threads, the checked out commit, the diff of a folder against a base commit, and unified diff text parsed into hunks and lines. | none of ours |
| `pkg/diffview/` | `suture.diffview` | Draws a parsed diff into a `ui.View`. | `suture.gitx` |
| `pkg/termview/` | `suture.termview` | A terminal panel on `pkg/pty`, `pkg/vt` and `pkg/ui/terminal`. | none of ours |

Small command-line and demo programs live under `tools/`, one workspace member each.

Dependencies point down the table only. The packages under `pkg/` know nothing about `app/`.

## The event contract

`pkg/model/model.blood` is the contract between the drivers and the window. A driver never touches a `Thread`. It produces `AgentEvent` values. The window gives each one to the turn rules, and only the rules call `Thread.push_user`, `Thread.apply` and `Thread.answer_approval`.

One turn looks like this:

1. The user sends a prompt. The window gives `Input.Send` to `suture.turns.step`.
2. The rules add the prompt to the transcript and return the effect `StartTurn`. The window starts a driver with the folder of the thread.
3. The driver starts the CLI and gives the file descriptor to watch. The window registers it with `Shell.fd(fd, msg)`.
4. When the descriptor has data, the loop delivers `msg`. The window asks the driver to read what is ready. The driver returns zero or more `AgentEvent` values, and holds any partial line until the rest arrives.
5. The window gives each event to the rules as `Input.Agent`, runs the effects and redraws.
6. `ApprovalRequested` stops the turn until the user answers. The window gives `Input.AnswerApproval` to the rules, and the effect `Answer` writes the answer to the CLI.
7. `TurnCompleted` or `Failed` ends the turn. The rules return `CloseDriver`, and `StartTurn` for the next prompt of the queue when one waits.

## The turn rules

`pkg/turns` decides, and the window acts. `app/rules.blood` is the one place that calls the rules. `App.feed` gives `step` a thread and one input, and runs the effects in order before the next input:

| Effect | What the window does |
|---|---|
| `StartTurn` | Starts a driver. A driver that does not start gives `Input.StartFailed`. |
| `Answer` | Calls `answer` of the driver. A false result gives `Input.AnswerNotDelivered`. |
| `Interrupt` | Calls `interrupt` of the driver, and starts a timer of `STOP_CONFIRM_MS` (2 seconds). When the timer ends and the same driver still has that interrupt, the window gives `Input.StopUnconfirmed`. |
| `CloseDriver` | Stops watching the descriptor and closes the driver. |
| `SaveThread` | Saves the thread with its turn state. |
| `Refused` | Shows the text of the refusal in one line above the composer, for 8 seconds. |

The rules never touch a process, a file or the clock. These rules are a port of the thread and turn logic of T3 Code, with T3 Code's own test cases as the check. `pkg/turns/RULES.md` has each rule and each place where Suture differs.

What the window adds around the rules:

- After a load, the window calls `recover` for each thread. A turn that was in progress when the app stopped shows as cancelled, and its queue is held.
- When the app ends, the window saves each thread that has a turn in progress, as it is, and closes the drivers. It gives the rules no input, so the next start cancels those turns through `recover`.
- A driver that lost its process (`Driver.end()` is `.Lost`) gives `Input.DriverEnded` in place of its last `Failed` event.
- The first prompt of a thread makes its worktree when the user asked for one, and records the project folder and the base commit of the thread.
- A delete of a thread gives `Input.Close`, then removes the worktree that the app made for it. Git refuses a worktree with changes. The worktree then stays, and one line tells the user.

## The queue and the delivery choice

A prompt that the user sends while a turn runs has one of two deliveries, as in T3 Code. It steers the turn, or it waits in the queue. The default is to steer, and the composer has a switch for it while a turn runs. The settings keep the choice.

| Key or click | What it does |
|---|---|
| Enter, or a click on the round button | Sends with the default delivery. |
| Cmd+Enter, or a click with Cmd down | Sends with the other delivery. The symbol of the button shows which one. |
| Cmd+Shift+Enter, or Ctrl+Enter | "Send now" for the first queued prompt. |
| Option+Up | Edits the last queued prompt in the composer. |
| Escape | Ends the edit of a queued prompt. With an empty composer, it stops the turn. A second Escape during the stop is the force stop. |

Suture's drivers cannot put a message into a turn that runs. So a steer stops the turn and starts it again with the message, in the same session (rule S5). The reply of the stopped turn gets the line "Stopped to send a new message".

The queue is at the end of the message list, above the composer. Each waiting prompt is a bubble with a dashed edge. Under it are its controls: move up, move down, "Send now", edit and remove. A held prompt has the mark "Held". A queue with more than three prompts shows two and a button for the rest. While the queue of a free thread is held and the composer is empty, the round button releases the queue.

The end of the message list shows how the last turn ended, from `thread.turn.outcome`: stopped by the user, force stopped, failed with its text, or cancelled by a restart of the app. The header and the sidebar show a stop that is in progress.

## The driver interface

A driver is a value that the window owns, one for each running thread. Every driver has these operations, with the same names and meanings:

- `start(provider, cwd, model, session_id, prompt)` starts a turn and returns the driver, or fails. An ACP agent starts with `start_acp(command, cwd, session_id, prompt)`.
- `fd()` gives the descriptor to watch.
- `drain()` reads what is ready without blocking and returns the events.
- `answer(request_id, allow)` answers an approval request.
- `interrupt()` asks the current turn to stop. The CLI gets a stop signal. The turn ends when the output of the CLI ends, and it gives no other event before that. An ACP agent gets the cancel notice of the protocol in place of the signal. Its turn ends when it answers the prompt, and its process stays.
- `end()` says how the turn ended: with a result of the CLI, lost (the process ended with no result), or interrupted.
- `close()` ends the child process with all its own children, and releases the descriptors. `suture.agent.settle(ms)` waits until those processes ended. The window calls it when it closes, so no agent process stays behind the app.

A second implementation, the fake driver, replays a recorded stream from a file with no child process. The window uses it for tests, screenshots and demo mode.

## ACP agents

A thread has a provider: `Claude`, `Codex` or `Acp`. For `Acp`, `Thread.agent` is the id of the agent in the list of agents. The window builds that list when it starts, in this order:

1. The entries of `agents.json` in the data folder. A person edits this file by hand. Each entry has an `id`, a `name`, a `command` and its `args`. An entry that is not valid gives one warning in the sidebar, and the other entries load.
2. The agents of the ACP registry that T3 Code reads, when the program of the agent is on the PATH. `suture.agent.registry_agents()` has the list.
3. The two npm packages that put ACP in front of Claude Code and Codex, when `npx` is on the PATH.

The window builds the list from files and from the PATH only. It starts no agent to read its abilities. An agent starts when a thread that uses it sends a prompt.

An entry of the file wins over a known agent with the same id. The command of an agent runs with no shell. The program and each argument are separate values from the list to `posix_spawnp`.

An ACP process can take more than one prompt, and its start is slow: an npm adapter needs about 9 seconds before it takes the first prompt. So the window keeps the process of an ACP agent after its turn (`Driver.reusable()`), and the next turn of the thread sends its prompt to that process (`Driver.prompt()`). The rules see none of this. For them the driver is closed after each turn. The window keeps at most two such processes of agents that can load a session, and ends the oldest. A process of an agent that cannot load a session always stays until the thread goes away, the thread changes its agent or the app ends, because its session ends with it.

An agent says in `initialize` whether it can load an earlier session. The driver reports that as the event `SessionLoad`, and the thread keeps it in `Thread.loads_sessions`. `suture.turns.capabilities` reads it: an agent that cannot load a session cannot continue a stopped turn in a new process, so the rules do not stop its turn for a steer (rules S11, S12 and S13). After a start of the app, such an agent starts a new session, and the reply of that turn has the line "The agent could not continue the earlier session, so this turn starts a new one" (rule E8).

A thread keeps one session id for each agent that it used (`TurnState.parked`). A change back to an agent continues the session of that agent.

## Panels

The window draws replies with `suture.mdview`, one `Document` for each text part. A document that is out of view draws as an empty box of its known height. A user message keeps each line that the user typed. A link that is no `http` or `https` address draws as plain text.

Each thread has its own terminal from `suture.termview`, which starts the first time the user shows the panel for that thread.

The Changes panel shows the diff of the thread's folder with `suture.diffview`. The diff is against the base commit of the thread: the commit that the folder had before the first prompt. So a commit that the agent makes still shows.

Git needs about 150 ms for one diff, in six processes, and that is too long for the window loop. So the window starts itself a second time with `--diff-of DIR --base REV --out FILE --detach`. That process reads the diff and writes the result to FILE. A timer of 8 ms looks for the file, and the panel shows the result when it is there. With a diff of 5,000 lines, the longest stop of the loop is about 10 ms. Before this change it was about 175 ms. A run that does not know its own program, for example a test, reads the diff on the loop.

All other git calls and the store run on the loop. Each of them is one or two short processes or one file.

## Look

The target is the look of T3 Code: its layout, colors, spacing, radii and fonts, in a dark theme and a light theme. All visual constants live in one file, `app/theme.blood`. Every other file reads them from there.

## Out of scope

Phone and remote access, the browser preview, pull request links, issue trackers and scheduled tasks.
