---
name: mac-memory-cleanup
description: Diagnose memory pressure on macOS and recommend safe cleanup actions. Use when Codex needs to help a user inspect RAM usage, understand `memory_pressure` or `vm_stat`, identify large apps, reduce swap-heavy slowdowns, or clean up Mac memory without using unsafe "booster" tactics.
---

# Mac Memory Cleanup

## Overview

Diagnose whether a Mac is truly under memory pressure, then guide the user through the safest effective cleanup steps. Start with a fresh snapshot, interpret the numbers conservatively, and prefer targeted app cleanup over aggressive process killing.

## Workflow

1. Run `scripts/memory_snapshot.py` to capture a quick memory baseline.
2. Read `references/macos-memory-guide.md` when you need help interpreting the output or choosing a cleanup order.
3. Summarize the situation in plain language: severity, likely offenders, and the lowest-risk next action.
4. Ask before quitting or killing user-facing apps.
5. Escalate from closing apps to reboot advice only when memory pressure stays high.

## Collect A Snapshot

Run:

```bash
python3 scripts/memory_snapshot.py
```

If the user wants structured output, run:

```bash
python3 scripts/memory_snapshot.py --format json
```

If the script cannot collect one command in the current environment, continue with the available data and call out the missing command explicitly.

## Interpret The Snapshot

- Prioritize `memory_pressure` over "free RAM" alone.
- Treat browsers, IDEs, Docker, virtual machines, and Electron apps as common offenders.
- Use the heuristics in `references/macos-memory-guide.md` when deciding whether the state is `healthy`, `watch`, or `high`.
- Trust user-visible symptoms when the metrics are borderline.

## Recommend Actions

Prefer this order:

1. Close obviously unneeded high-memory apps or browser windows.
2. Restart a single suspicious app if it appears leaky.
3. Pause or stop containers or virtual machines that are no longer needed.
4. Suggest a reboot if swap pressure remains high after targeted cleanup.

When the user asks for automation, stay conservative. Prefer producing a ranked list of offenders and asking what they want to quit rather than terminating processes unprompted.

## Safety Rules

- Do not recommend third-party "RAM cleaner" apps by default.
- Do not use `kill -9` as a first move.
- Do not terminate macOS system processes or daemons unless the user explicitly asks.
- Do not overstate the meaning of free RAM on macOS.
- Explain tradeoffs before any disruptive action.

## Resources

- `scripts/memory_snapshot.py`: collect a lightweight snapshot using built-in macOS commands.
- `references/macos-memory-guide.md`: interpret the snapshot and choose safe next steps.
