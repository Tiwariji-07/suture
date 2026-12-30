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

- The repository is `~/Documents/oss/suture`. Several agents edit this one checkout at the same time, each in its own folders.
- Change only the folders your task names. If you need a change anywhere else, `pkg/model` included, describe it in your final report.
- The orchestrator runs git. Leave the index and the branches alone: no `git add`, no commit, no stash, no checkout.
- Name your folder in each Blood command (`blood test pkg/agent/`), so that another agent's half-written file does not fail your run. `blood build` loads every package: if it reports a syntax error in a folder that is not yours, wait a minute and run it again.
- Add a dependency with `blood pkg add` from your package folder, one at a time. `package.lock` in the root is shared.
- Run `export BLOOD_JOBS=3` in every shell. This Mac has little free memory. If a command reports a lock or a busy store, wait and run it again. Keep the cache in `~/.cache/blood`.
- The toolchain is pinned in `workspace.blood`. Keep the pin.
- Background input reaches the window through `Shell.fd(fd, msg)` in the `ui.app.Runner` loop. All app state lives on that one loop.
- Network traffic goes through the agent CLIs, `git` or `curl` as child processes. Blood's TLS is unaudited.
- Every package has tests in a sibling `*_tests.blood` file. Tests run with no network and no agent CLI: use recorded fixtures under the package's `testdata/` folder.
- This repository is public. Keep the home folder path, email addresses, account ids and tokens out of every file.
- The user works on this Mac. Look at UI work through an off-screen screenshot. Open a real window only for a short check of input, then close it.

## Finish gate

Run from the repository root, for each folder you own. All pass before you report done:

```sh
blood test <folder>/
blood check <folder>/
blood lint <folder>/
```

A program also builds: `blood build <entry> -o build/<name>`. A UI change also needs a look: run the program with `--screenshot build/shots/<name>.png`, open the PNG and compare it with the target.
