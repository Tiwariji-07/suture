# Suture

A native app for running many coding agents side by side, written in [Blood](https://blood-lang.org).

Suture starts Claude Code and Codex as child processes, streams their replies into one window, asks you before a tool runs, and shows the diffs. Its layout and look follow [T3 Code](https://github.com/pingdotgg/t3code). It is a fan project and is not part of T3 Code, Anomaly, Anthropic or OpenAI.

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

## Layout

[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) describes the packages and how agent events reach the window.

## License

MIT. The thread and turn rules in `pkg/turns` are a port of logic from T3 Code, which is also MIT licensed. [pkg/turns/NOTICE.md](pkg/turns/NOTICE.md) names the source and holds its license text.
