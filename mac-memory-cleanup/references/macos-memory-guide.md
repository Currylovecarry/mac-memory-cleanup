# macOS Memory Guide

Use this reference when the user needs help interpreting memory metrics or choosing a safe cleanup action before broader cache cleanup.

## Signals To Prioritize

- Prefer `memory_pressure` over "free RAM" alone. macOS intentionally uses spare RAM for cache.
- Treat repeated beachballs, app freezes, rising swap usage, or a low memory-pressure free percentage as stronger evidence than a single snapshot.
- Inspect the largest apps first: browsers, Electron apps, IDEs, Docker, virtual machines, and photo/video tools.

## Heuristics

- `healthy`: memory free percentage is roughly 35% or higher and the machine is responsive.
- `watch`: memory free percentage is roughly 20% to 34%, or swapouts are growing while the user reports lag.
- `high`: memory free percentage is below 20%, or the user reports severe sluggishness, app reloads, and constant swap growth.

These are heuristics, not hard platform guarantees. If the raw output conflicts with the thresholds, trust the user-visible symptoms.

## Safe Cleanup Order

1. Capture a snapshot with `scripts/memory_snapshot.py`.
2. Identify the largest memory consumers.
3. Ask before quitting or killing a user app.
4. Close unneeded browser windows, tabs, containers, or virtual machines.
5. Restart the worst offending user app if it looks leaky.
6. Recommend a reboot only when pressure stays high after targeted cleanup.

## Ordinary-User Explanation Style

- Prefer short explanations such as "Your Mac is using memory normally" or "A few apps are pushing your Mac into swap."
- Avoid jargon unless you explain it immediately.
- If the user asks for comprehensive cleanup, separate "memory relief now" from "optional cache cleanup afterward."

## Safety Rules

- Do not call "free RAM" by itself a problem.
- Do not recommend random "memory booster" apps.
- Do not use `kill -9` first; prefer normal quit or `kill`.
- Do not terminate macOS system processes unless the user explicitly asks and understands the risk.
- Do not promise that a cleanup will improve battery life or CPU use unless the evidence supports it.
