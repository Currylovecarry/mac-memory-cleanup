---
name: mac-memory-cleanup
description: Diagnose memory pressure on macOS and guide safe, ordinary-user-friendly cleanup of memory, browser/app cache, temporary files, and background apps. Use when Codex needs to help a user understand `memory_pressure` or `vm_stat`, identify large apps, reduce swap-heavy slowdowns, clean common Mac caches comprehensively, or confirm risky cleanup actions before proceeding.
---

# Mac Memory Cleanup

## Overview

Diagnose whether a Mac is truly under memory pressure, then guide the user through a comprehensive but ordinary-user-safe cleanup flow. Start with a fresh snapshot, interpret the numbers conservatively, and prefer plain-language confirmation before any action that may quit apps or delete caches.

## Workflow

1. Run `scripts/memory_snapshot.py` to capture a quick memory baseline.
2. Read `references/macos-memory-guide.md` for memory interpretation and `references/cache-cleanup-guide.md` for broader cleanup scope.
3. Summarize the situation in plain language for an ordinary user: what is happening, what is safe to clean, and what tradeoffs exist.
4. Present the cleanup plan in increasing-risk order and require confirmation before any disruptive step.
5. Escalate from closing apps to cache deletion or reboot advice only when earlier steps are insufficient or the user asks for comprehensive cleanup.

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

## Cleanup Scope

For this skill, "comprehensive cleanup" means covering the major ordinary-user-safe areas:

1. High-memory apps and overloaded browser sessions.
2. Background/login items the user does not need right now.
3. Browser cache and app cache, with confirmation.
4. User cache folders such as `~/Library/Caches`, with confirmation.
5. Optional broader cleanup such as Trash or leftover Downloads files when the user wants it.

Do not jump straight to deleting system-level cache directories.

## Interpret The Snapshot

- Prioritize `memory_pressure` over "free RAM" alone.
- Treat browsers, IDEs, Docker, virtual machines, and Electron apps as common offenders.
- Use the heuristics in `references/macos-memory-guide.md` when deciding whether the state is `healthy`, `watch`, or `high`.
- Trust user-visible symptoms when the metrics are borderline.
- If the user wants broader cleanup, read `references/cache-cleanup-guide.md` before suggesting file deletion.

## Recommend Actions

Prefer this order:

1. Close obviously unneeded high-memory apps or browser windows.
2. Restart a single suspicious app if it appears leaky.
3. Disable or pause unnecessary background/login items for the current session.
4. Offer browser cache or app cache cleanup with an explanation of the side effects.
5. Offer targeted cleanup inside `~/Library/Caches` rather than blanket deletion.
6. Suggest a reboot if swap pressure remains high after targeted cleanup.

When the user asks for automation, stay conservative. Prefer producing a ranked list of offenders and asking what they want to quit or clean rather than terminating processes or deleting files unprompted.

## Confirmation Protocol

Before any risky action, present:

1. What will be cleaned, quit, or deleted.
2. What the likely side effect is.
3. A yes/no confirmation request in plain language.

Use this confirmation standard for:

- quitting or force quitting apps,
- clearing browser cache,
- deleting anything under `~/Library/Caches`,
- emptying Trash,
- deleting large user files outside obvious temp/cache locations.

## Safety Rules

- Do not recommend third-party "RAM cleaner" apps by default.
- Do not use `kill -9` as a first move.
- Do not terminate macOS system processes or daemons unless the user explicitly asks.
- Do not overstate the meaning of free RAM on macOS.
- Explain tradeoffs before any disruptive action.
- Do not suggest blanket deletion of system caches for ordinary users.

## Resources

- `scripts/memory_snapshot.py`: collect a lightweight snapshot using built-in macOS commands.
- `references/macos-memory-guide.md`: interpret the snapshot and choose safe next steps.
- `references/cache-cleanup-guide.md`: expand from memory relief into broader cache cleanup safely.
