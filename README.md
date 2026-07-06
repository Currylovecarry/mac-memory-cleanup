# mac-memory-cleanup

A Codex skill for ordinary users who want comprehensive but safe Mac memory and cache cleanup guidance.

## What this repo includes

- `mac-memory-cleanup/SKILL.md`: the actual skill instructions
- `mac-memory-cleanup/scripts/memory_snapshot.py`: a lightweight macOS memory snapshot script
- `mac-memory-cleanup/references/macos-memory-guide.md`: interpretation and safety guidance
- `mac-memory-cleanup/references/cache-cleanup-guide.md`: safe cache-cleanup scope and confirmation prompts

## What this skill focuses on

- RAM pressure and swap symptoms
- Heavy apps and browser sessions
- Background/login items
- User-safe cache cleanup such as `~/Library/Caches`
- Plain-language safety confirmations before disruptive steps

## Local validation

```bash
python3 /Users/chenqi/.codex/skills/.system/skill-creator/scripts/quick_validate.py ./mac-memory-cleanup
python3 ./mac-memory-cleanup/scripts/memory_snapshot.py
```

## Install locally for Codex

Copy or symlink the `mac-memory-cleanup` folder into `~/.codex/skills/` so Codex can discover it automatically.

## Publish to GitHub

```bash
git init
git add .
git commit -m "Add mac-memory-cleanup skill"
gh repo create mac-memory-cleanup --public --source=. --remote=origin --push
```
