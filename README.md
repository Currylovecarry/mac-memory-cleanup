# mac-memory-cleanup

A starter Codex skill for diagnosing memory pressure on macOS and recommending safe cleanup steps.

## What this repo includes

- `mac-memory-cleanup/SKILL.md`: the actual skill instructions
- `mac-memory-cleanup/scripts/memory_snapshot.py`: a lightweight macOS memory snapshot script
- `mac-memory-cleanup/references/macos-memory-guide.md`: interpretation and safety guidance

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
