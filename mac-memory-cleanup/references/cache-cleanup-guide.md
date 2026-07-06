# Safe Cache Cleanup Guide

Use this reference when the user asks for broader cleanup beyond RAM pressure and wants to remove caches or temporary files safely.

## Ordinary-User Scope

Stay inside user-space cleanup first:

1. Browser tabs, windows, and browser cache.
2. Large user apps that can be restarted safely.
3. Login items and background apps the user does not need right now.
4. User cache folders under `~/Library/Caches`.
5. App-specific temporary files that are clearly recreatable.
6. Trash and obvious leftovers in Downloads if the user wants broader cleanup.

Avoid system-level cleanup by default:

- Do not delete `/System` content.
- Do not delete `/Library/Caches` or `/private/var` blindly for ordinary users.
- Do not recommend SIP changes, sudo cleanup commands, or third-party cleaner apps by default.

## Safe Cleanup Categories

### Browser Cleanup

- Close unused tabs and windows first.
- Clear browser cache only with confirmation because sites may need to re-download assets or sign in again.

### App Restart Cleanup

- Quit and reopen memory-heavy apps such as browsers, chat apps, creative tools, or IDEs.
- Prefer a normal quit before force quit.

### Background Items

- Review login items in System Settings.
- Suggest disabling only items the user recognizes.

### User Cache Folders

- Focus on `~/Library/Caches`.
- Prefer targeting obviously large app cache folders instead of deleting everything at once.
- Tell the user caches may rebuild and the first app launch afterward may be slower.

### Trash And Downloads

- Offer this only when the user wants "comprehensive cleanup" rather than memory relief alone.
- Ask before deleting anything that is not clearly disposable.

## Confirmation Rules

Require an explicit yes before any action that:

- quits an app,
- clears browser cache,
- deletes files from `~/Library/Caches`,
- empties Trash,
- removes large files from Downloads.

Use plain-language confirmation prompts such as:

- "I found a large Chrome cache folder. Do you want me to remove it? Chrome may reload site assets afterward."
- "This app is using a lot of memory. Do you want to quit it now and reopen it afterward?"
- "I can empty Trash as part of the broader cleanup. Do you want to do that now?"
