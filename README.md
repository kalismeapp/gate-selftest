# gate-selftest

A green check proves nothing until you have seen it turn red.

`gate_selftest.py` runs each of your checks twice: once on a clean copy of the repository, where
it must pass, and once on a copy where the defect it claims to catch has been injected, where it
must fail. A check that stays green on the injected defect is blind. One file, Python 3, no
dependencies.

## What it catches

A project has two checks: one for leftover debug prints, one for leftover TODO markers. Both are
green. The self-test injects the defect each one claims to catch:

```
$ python3 gate_selftest.py tools/gates.json
[healthy] no_print: red on the injected defect
[blind] no_todo: green despite the injected defect
```

The second check was `! grep -rn "TODO" src/ | grep -v "src/"`: the filter removes every line it
finds, so it could never fail. It had been green since day one, and nobody would have looked at
it. The fixed command is `! grep -rn TODO src/`.

## Use it

1. Copy `gate_selftest.py` into your repository.
2. Describe your checks in `tools/gates.json`, starting from [`gates.example.json`](gates.example.json).
3. Run `python3 gate_selftest.py tools/gates.json`.

Each check is described once, with the defect that must turn it red (appended at the end of
`file` before the check is rerun on the copy):

```json
{ "name": "no_todo",
  "command": ["sh", "-c", "! grep -rn TODO src/"],
  "covers": "TODO markers left in src/",
  "does_not_cover": "markers spelled differently (FIXME, XXX)",
  "counter_test": { "file": "src/app.py", "injection": "\n# TODO remove\n" } }
```

`does_not_cover` is there to be read before you rely on a green: a check answers one question,
and this field says which ones it does not.

## Verdicts

| verdict | meaning |
|---|---|
| healthy | green on the clean copy, red on the injected defect |
| blind | green despite the injected defect |
| already red | the check fails before any injection (a missing command included): the counter-test proves nothing |
| no counter-test | `counter_test` is incomplete, or its file does not exist |

The script exits 1 on any verdict other than healthy, and 2 when the register is unreadable or
empty: "I could not look" is never a green.

## Limits

- Commands run from the repository root, the parent of the folder holding the register (so
  `tools/gates.json` means the root is the folder above `tools/`).
- The repository is copied to a temporary folder for each check (`.git`, `node_modules`,
  `__pycache__` and `.venv` are skipped), and each command has 120 seconds.
- The defect is only ever appended at the end of one file, inside the copy. A check whose defect
  cannot be written that way needs another kind of test.
- The example and the tests use `sh` and `python3`: they assume macOS, Linux or another POSIX
  shell. On Windows, write each command for your own shell.
- Its own tests: `python3 -m unittest discover -s tests` (Python 3.9 or later).

## Where it comes from

It is one of the guards of a [working method for Claude Code](https://github.com/kalismeapp/methode),
where every check is accepted only after its counter-test. Claude and Claude Code are trademarks
of Anthropic; this repository is independent and is neither affiliated with nor endorsed by
Anthropic.

## License

[MIT](LICENSE). Author: Hakan Kaynar.
