# File map

<!-- Every file/folder is either explained or parked — no mystery boxes. -->
<!-- known: explained in the learner's own words | parked: honest one-liner for now, deep dive scheduled | generated: machine-made, never edit, always rebuildable -->

## /
- pcie_check.py — known (2026-10-27) — the script itself; the one file that goes to the test servers. Reads the component name from the command line with argparse and prints `Checking: <name>`, all inside `main()`. `--help` shows your description and help text. Then it runs `lspci` through `subprocess`, captures its text, splits stdout into a list of lines called `devices`, then hands the lowercased name and `devices` to `find_bus_ids`. That function, above `main()`, loops over the lines and, for lines containing the name (line lowercased too, so `micron` finds `Micron`), splits the line at spaces, collects the first piece, the bus ID, and returns the list. `main()` keeps it in `bus_ID` and prints it and its length (2026-10-29, lessons 4.1–4.3; the stdout/stderr and device-list prints are commented out for now) → [[return-values]]. Between them, `link_is_ok(lnksta_line)` (2026-11-23, lesson 6.2; tutor wrote the `def` line, you wrote the body) takes one `LnkSta` line and returns `False` if it contains "downgraded" or has no `LnkSta` at all, else `True`. `check_link(bus_id)` (2026-11-24, lesson 6.3; tutor wrote the `def` line and docstring, you wrote the body) loops over the bus IDs, runs `sudo lspci -s <id> -vv | grep -i lnksta` as one shell string, and prints `<bus ID> Pass` or `Fail` through `link_is_ok`; `main()` calls it → [[if-else]] [[booleans]] [[substring-search]] [[subprocess]]. Since 2026-11-24 (lesson 6.4) you rewrote `link_is_ok` yourself: it now takes the list of `LnkSta` lines, uses `import re` and the pattern `^\s*LnkSta:` (so `LnkSta2` is not a match), returns False on a downgraded line, True on a healthy one, and False after the loop when no `LnkSta` line was found; `check_link` passes it `stdout.splitlines()` → [[regular-expressions]]. The main guard at the bottom runs `main()` only when the file is run directly, so tests can import it → [[running-a-python-script]] [[functions]] [[argparse]] [[main-guard]] [[subprocess]]
- test_pcie_check.py — known (2026-10-30) — your tests; pytest finds it because the name starts with `test_`. Never goes to the servers. The tutor wrote line 1, `from pcie_check import find_bus_ids`, which brings in your function; the main guard means the import doesn't run `main()` or `lspci`. You wrote the rest: read `samples/lspci_laptop.txt`, split it into lines, and `test_pcie_link` asserts that `bridge` gives exactly the five bus IDs you read off the sample yourself. Since 2026-11-23 (lesson 6.2) line 1 also imports `link_is_ok` (tutor-added), and `test_link` still has two older asserts. Since 2026-11-24 (lesson 6.5) you also wrote one test per sample: `test_healthy_link`, `test_speed_downgraded`, `test_width_downgraded`, `test_not_root` (all through `link_is_ok`), and `test_no_match` (`find_bus_ids` gives `[]`); 7 tests pass → [[test-files]] [[booleans]] [[reading-files]] [[pytest]]
- learning/scratch/temps.txt + reading-files.py — known (2026-10-30) — drill: read a 3-line temperature file, count its lines, then print only the sensor names → [[reading-files]]
- learning/scratch/test-files.py — known (2026-10-30) — drill: two small functions and a `test_` function for each; run with `pytest learning/scratch/test-files.py` (plain `pytest` skips it because the name starts with `test-`, not `test_`) → [[test-files]]. 2026-11-02 (lesson 5.5): also the failure-report drills — wrong expected value, then a broken `< 3000`; both restored → [[pytest-failure-report]]
- .gitignore — known (2026-10-27) — names Git should ignore: `__pycache__/` and, since 2026-10-30, `.venv` → [[gitignore]]
- .venv/ — generated (2026-10-30) — this project's virtual environment: a private Python (`bin/python`, `bin/pip`, `bin/activate`) and package space (`lib/.../site-packages`), built by `python3 -m venv .venv`. `pyvenv.cfg` records the Python it came from. Activate per terminal with `source .venv/bin/activate`. Since 2026-10-30 holds pytest 9.2.0 and its dependencies (`pluggy`, `iniconfig`, ...), installed with `pip install pytest`. Never edit, ignored by Git, always rebuildable → [[virtual-environment]]
- learning/scratch/virtual-environment.py — known (2026-10-30) — drill: print the path of the Python running the file (`sys.executable`) → [[virtual-environment]]
- learning/scratch/pip-install.py — known (2026-10-30) — drill: print where `pip` was loaded from (`pip.__file__`); the venv's Python and the laptop's Python find different copies → [[pip-install]]
- samples/ — known (2026-10-30) — saved `lspci` outputs that tests read instead of running `lspci`. Never goes to the servers. One file per machine or case; never re-save over a file a test depends on → [[sample-data]]
- samples/lspci_laptop.txt — known (2026-10-30) — plain `lspci` from this laptop (22 lines, one per device), saved with `lspci > samples/lspci_laptop.txt`. The input for the first `find_bus_ids` test in 5.4 → [[sample-data]] [[output-redirection]]
- samples/lspci_0200_output.txt — known (2026-11-02) — the **healthy** sample: full root `lspci -vv` of the I225-IT Ethernet at 02:00.0, `LnkSta: Speed 5GT/s (ok), Width x1 (ok)`. Saved from a root shell, owner fixed with `chown`. Input for the PASS/FAIL tests from 6.2 → [[lspci-output-format]] [[sample-data]]
- samples/lspci_speed_downgraded.txt — known (2026-11-24) — hand-edited copy of the healthy sample: the `LnkSta:` line says `Speed 2.5GT/s (downgraded)`. Not a real server capture. Input for `test_speed_downgraded` → [[sample-data]]
- samples/lspci_width_downgraded.txt — known (2026-11-24) — hand-edited copy of the healthy sample: the `LnkSta:` line says `Width x1 (downgraded)`. Not a real server capture. Input for `test_width_downgraded` → [[sample-data]]
- samples/lspci_not_root.txt — known (2026-11-24) — real non-root `lspci -vv -s 02:00.0` output: `Capabilities: <access denied>`, no `LnkSta` line. Input for `test_not_root`, which must never say PASS → [[sample-data]] [[lspci-root-access]]
- learning/scratch/booleans.py — known (2026-11-02) — drill: `link_speed_check` returns True for 16 GT/s or more; `link_width_check(lnkcap, lnksta)` (drill 2, finished 2026-11-23) returns True when the LnkSta width is narrower than LnkCap → [[booleans]]
- learning/scratch/if-else.py — known (2026-11-24) — drill: loop over three temperatures and print each with Ok or Hot → [[if-else]]
- learning/scratch/lspci-output-format.txt — known (2026-11-02) — drill: root `lspci -vv` of 00:1c.0, to find LnkCap and LnkSta → [[lspci-output-format]]
- .pytest_cache/ — generated (2026-10-30) — pytest's notes between runs (e.g. which tests failed last time). Ignores itself in Git through its own ignore file. Never edit, safe to delete → [[pytest]]
- learning/scratch/output-redirection.txt — known (2026-10-30) — drill: `ls` output saved with `>`, then overwritten by `whoami` → [[output-redirection]]
- learning/scratch/venv-home.py — known (2026-10-30) — drill: print `sys.prefix` and `sys.base_prefix`; equal outside a venv, different inside → [[virtual-environment]]
- .claude/settings.local.json — parked (2026-10-29) — Claude Code's saved permission choices for this folder (commands the tutor may run without asking). Not part of the script. Committed in 2b5422a; "local" files usually stay out of Git, so decide whether to add `.claude/` to `.gitignore` the next time we touch it
- __pycache__/ (root and learning/scratch/) — generated (2026-10-27) — Python's compiled copies, made on import. Never edit, ignored by Git, always rebuildable
- learning/scratch/main-guard.py — known (2026-10-27) — drill: print `__name__` and run a fan check only under the main guard → [[main-guard]]
- learning/scratch/fan_tools.py — known (2026-10-27) — drill 2: same as main-guard.py, with an importable name → [[main-guard]]
- learning/scratch/run_fans.py — known (2026-10-27) — drill 2: imports fan_tools to show `__name__` becomes `fan_tools`. Found empty (0 bytes) on 2026-10-29, cause unknown → [[main-guard]]
- learning/scratch/ — known (2026-10-26) — your practice files for drills; never part of the real script
- learning/scratch/variables.py — known (2026-10-26) — drill: build a PCIe address like `3b:00.1` from variables → [[strings]]
- learning/scratch/functions.py — known (2026-10-27) — drill: one function that prints a line per slot number, called three times → [[functions]]
- learning/scratch/argparse_drill.py — known (2026-10-27) — drill: read one bus ID from the command line and print it in capitals. Not named `argparse.py`, which would hide the real module → [[argparse]]
- learning/scratch/argparse_link.py — known (2026-10-27) — drill: two command-line arguments (bus ID, link speed) in one sentence → [[argparse]]
- learning/scratch/lists.py — known (2026-10-29) — drill: a list of fan speeds, printing the count, first and last → [[lists]]
- learning/scratch/splitting-strings.py — known (2026-10-29) — drill: split a fan sensor reading into pieces, print the count and the speed → [[splitting-strings]]
- learning/scratch/building-lists.py — known (2026-10-29) — drill: build a new list of fan names in capitals, print it and its count → [[building-lists]]
- learning/scratch/return-values.py — known (2026-10-29) — drill: a function that returns a link width as a percentage of the maximum; the caller stores and prints it → [[return-values]]
- learning/scratch/for-loops.py — known (2026-10-29) — drill: loop over three temperature readings and print one line each → [[for-loops]]
- learning/project.md — known (2026-10-16) — your project, MVP, and trunk
- learning/plan.md — known (2026-10-26) — the build plan and locked decisions
- learning/knowledge-graph.md — known (2026-10-26) — the living map of what you actually know
- learning/file-map.md — known (2026-10-26) — this file: why every file in the repo exists
- .git/ — generated (2026-10-26) — hidden folder where Git stores every commit; this is what makes the folder a repo. Never edit by hand → [[git-init]]

<!-- Outside the project: ../git-practice/ is a throwaway Git practice repo, not part of this project. -->
<!-- Outside the project: ../fake-github.git/ is a bare repo acting as git-practice's "GitHub" (its origin). Throwaway. -->

## GitHub
- origin → https://github.com/thanhtunggc92/PCIe_check — the online copy of this repo; `git push` sends commits here → [[git-remote]]

