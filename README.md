# Suture

A native app for running many coding agents side by side, written in [Blood](https://blood-lang.org).

Suture starts Claude Code, Codex and each agent that speaks the [Agent Client Protocol](https://agentclientprotocol.com) (ACP) as child processes, streams their replies into one window, asks you before a tool runs, and shows the diffs. Its layout and look follow [T3 Code](https://github.com/pingdotgg/t3code). It is a fan project and is not part of T3 Code, Anomaly, Anthropic or OpenAI.

> Suture is an experiment on a language that is in early pre-alpha. Expect bugs.

## Build

You need macOS 15 or later on Apple Silicon, the Xcode Command Line Tools, and Blood 0.0.26.

```sh
curl -fsSL https://blood-lang.org/install.sh | sh -s -- --version 0.0.26
export PATH="$HOME/.blood/bin:$PATH"

blood test
blood build suture.main -o build/suture
./build/suture
```

To talk to an agent, install and sign in to [Claude Code](https://claude.com/claude-code) or [Codex](https://github.com/openai/codex) first.

## ACP agents

The provider picker under the text shows Claude and Codex first. After them it shows the ACP agents that Suture can start: the known agents whose program is on your PATH, for example `gemini`, `opencode` or `copilot`, and two npm packages that put ACP in front of Claude Code and Codex when `npx` is on your PATH.

To add an agent, edit `agents.json` in the data folder, which is `~/Library/Application Support/Suture` unless `SUTURE_HOME` names a different one. Suture reads the file when it starts.

```json
{
  "version": 1,
  "agents": [
    { "id": "gemini-nightly", "name": "Gemini (nightly)", "command": "/opt/gemini/bin/gemini", "args": ["--acp"] }
  ]
}
```

The `id` names the agent in a saved thread, so keep it when you change the command. It has letters, digits, `-`, `_` and `.`. The command runs with no shell: the program and each argument are separate values. An entry with the id of a known agent replaces that agent.

## Layout

[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) describes the packages and how agent events reach the window.

## License

MIT. The thread and turn rules in `pkg/turns` are a port of logic from T3 Code, which is also MIT licensed. [pkg/turns/NOTICE.md](pkg/turns/NOTICE.md) names the source and holds its license text.
