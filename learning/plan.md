# Learning plan: PCIe Link Check

## Locked decisions
- Language: Python 3, standard library only — already on every server, common in hardware test/validation jobs, nothing to install on servers without internet.
- Data source: run `lspci` via `subprocess` and parse its text — mirrors the manual workflow, and lspci already gives the `(ok)` / downgraded verdict.
- Command-line input: `argparse` — free `--help` and error messages; makes the v2 "several components at once" feature cheap.
- Testing: `pytest` (laptop only) with saved `lspci` output as sample files — the only way to test FAIL paths without a broken server.
- Code hosting: Git + GitHub — backup, and proof of work for the job switch.
- Shape and deployment: one file, `pcie_check.py`, compatible with Python 3.9 (oldest seen on test servers); copied by `git clone`, `scp`, or USB.

## Sections
### 1. Setup  [x] done
**Deliverable:** `python3 pcie_check.py` prints a line, and the project is committed and pushed to GitHub.
**Concepts:** running-a-python-script, git-init, git-commit, git-push, github-repo
- [x] 1.1 Create `pcie_check.py` and run it — it prints one line in your terminal
- [x] 1.2 Turn the folder into a Git repository and make your first commit
- [x] 1.3 Create the GitHub repo and push your first commit to it
- [x] 1.4 The daily loop: change the script, commit, push — see it on GitHub

### 2. Reading your input  [x] done
**Deliverable:** `python3 pcie_check.py nvme` prints `Checking: nvme`, and `--help` shows usage.
**Concepts:** variables, strings, functions, argparse, main-guard
- [x] 2.1 Variables and strings: the script keeps the component name in a variable and prints `Checking: nvme` from it
- [x] 2.2 Functions: move the printing into a `main()` function and call it — output unchanged
- [x] 2.3 argparse: read the component name from the command line — `python3 pcie_check.py nvme` prints `Checking: nvme`
- [x] 2.4 `--help` and the main guard: add help text, protect `main()` with `if __name__ == "__main__":`, commit and push

### 3. Running lspci from Python  [x] done
**Deliverable:** `python3 pcie_check.py ethernet` prints the matching lspci lines.
**Concepts:** subprocess, lists, for-loops, case-insensitive-matching
- [x] 3.1 subprocess: the script runs `lspci` itself and prints its whole output after `Checking: nvme`
- [x] 3.2 lists: split that output into a list of lines and print how many devices lspci found
- [x] 3.3 for-loops: walk the lines and print only the ones that contain the component name
- [x] 3.4 case-insensitive matching: `nvme` also finds the `NVMe` lines; commit and push

### 4. Pulling out bus IDs  [x] done
**Deliverable:** the script prints just the bus IDs (`17:00.0`, `17:00.1`, ...).
**Concepts:** splitting-strings, building-lists, return-values
- [x] 4.1 splitting strings: for each matching line, print only its first piece — the bus ID (`17:00.0`) — instead of the whole line
- [x] 4.2 building lists: collect those bus IDs into a list, then print the list and how many were found
- [x] 4.3 return values: move the matching into a function that takes the component name and the lines and returns the list of bus IDs; `main()` prints it, output unchanged
- [x] 4.4 commit and push section 4

### 5. Your first tests  [x] done
**Deliverable:** `pytest` checks the bus-ID code against saved sample files, all green.
**Concepts:** virtual-environment, pytest, test-files, sample-data
- [x] 5.1 virtual environment: create `.venv`, activate it, and see `python` point inside the project; keep `.venv/` out of Git
- [x] 5.2 install pytest into the venv; `pytest` runs and reports that it found no tests
- [x] 5.3 sample data: save a real `lspci` output into a sample file in the project
- [x] 5.4 first test: a test file feeds the sample's lines to `find_bus_ids` and checks the bus IDs; `pytest` is green
- [x] 5.5 break a test on purpose, read pytest's failure report, fix it; commit and push section 5

### 6. Reading link status  [x] done
**Deliverable:** each device prints PASS or FAIL, including width-only downgrades, with tests for the five sample cases.
**Concepts:** lspci-output-format, substring-search, if-else, booleans, pcie-link-status
- [x] 6.1 lspci output format: run `sudo lspci -vv -s <bus ID>` on one device, find its `LnkCap` and `LnkSta` lines, and save the output as a healthy sample in `samples/`
- [x] 6.2 booleans: a function takes one `LnkSta` line and returns `True` when nothing on it says downgraded, `False` otherwise; tested on a healthy and a speed-downgraded line
- [x] 6.3 if-else: for each bus ID, the script runs `lspci -vv -s <bus ID>`, finds the `LnkSta` line, and prints the bus ID with PASS or FAIL
- [x] 6.4 edge cases: a width-only downgrade prints FAIL, and a device with no `LnkSta` line (not root) never prints PASS
- [x] 6.5 tests for the five sample cases, all green; commit and push section 6

### 7. Summary and safety rails  [x] done (commit and push pending)
(Moved here from 6.5: the mixed case, 3 ok and 1 downgraded, needs the summary line first.)
**Deliverable:** summary line like `1 of 4 FAILED: 3b:00.0`, plus loud errors for no match, not root, or lspci missing.
**Concepts:** f-strings, exit-codes, exceptions, sys-exit, lspci-root-access
- [x] 7.1 return instead of print: `check_link` returns True/False for each device, and `main()` prints the PASS/FAIL line and keeps a list of the failed bus IDs
- [x] 7.2 summary line with f-strings: after the loop, print `1 of 4 FAILED: 3b:00.0` (or `All 4 PASSED`)
- [x] 7.3 exit codes: the script exits 1 when anything failed, 0 when all passed; see it with `echo $?`
- [x] 7.4 no match: no bus IDs found prints a loud message to stderr and exits with a non-zero code (`sys.exit`)
- [x] 7.5 not root: detect that the script is not running as root and stop with a clear message
- [x] 7.6 lspci missing: catch the error when `lspci` is not installed (exceptions); commit and push section 7

### 8. Going live  [ ] not started
**Deliverable:** the script runs on a real test server and matches the result of the manual method.
**Concepts:** copying-to-servers, readme, verifying-against-manual-method, python-version-compatibility

## Test sample cases (for sections 5–7)
1. Healthy output (the X710 sample)
2. One link speed downgraded
3. Width-only downgrade (`Speed ... (ok), Width x4 (downgraded)`)
4. Mixed: 3 ok, 1 downgraded
5. No match (empty output)
6. Not root: `Capabilities: <access denied>`, no `LnkSta` line — must NOT report PASS
