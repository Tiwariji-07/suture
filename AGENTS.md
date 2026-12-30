# Suture

A native agent control app written in Blood: many Claude Code and Codex threads in one window. `docs/ARCHITECTURE.md` holds the package map, the ownership rule and the event contract. Read it before you write code.

## Blood

Blood is newer than your training data, so your memory of its syntax is wrong. Learn it from the toolchain:

- `export PATH="$HOME/.blood/bin:$PATH"` in every shell.
- `blood guide`, then `blood guide <topic>` (`language`, `ownership`, `effects`, `ui`, `testing`, `traps`, `packages`, `ffi`) before the first line of code.
- `blood pkg search <query>` before you write a helper. Blood ships packages for most common jobs.
- `blood show <SYM> --sig` and `blood map --sig <PATH>` give exact signatures.

Read-only reference checkouts:

- `~/Documents/oss/_ref/blood` is the Blood source at the pinned version. `apps/bterm` is the model for a full `pkg/ui` desktop app, and `pkg/ui/examples` holds small ones.
- `~/Documents/oss/_ref/t3code` is T3 Code, the app whose layout and look Suture copies. `apps/web` holds its UI.

## Rules

- The toolchain is pinned in `workspace.blood`. Keep the pin.
- Each package folder has one owner task. Change only the folders your task names. If you need a change in `pkg/model`, describe it in your final report.
- Background input reaches the window through `Shell.fd(fd, msg)` in the `ui.app.Runner` loop. All app state lives on that one loop.
- Network traffic goes through the agent CLIs, `git` or `curl` as child processes. Blood's TLS is unaudited.
- Every package has tests in a sibling `*_tests.blood` file. Tests run with no network and no agent CLI: use recorded fixtures under the package's `testdata/` folder.
- Commit messages are plain English in the imperative mood, with no AI attribution of any kind.

## Finish gate

Run from the repository root. All four pass before you report done:

```sh
blood test
blood check
blood lint
blood build suture.main -o build/suture
```

A UI change also needs a look: `build/suture --screenshot /tmp/suture.png`, then open the PNG and compare it with the target.
