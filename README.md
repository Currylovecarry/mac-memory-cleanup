# mac-memory-cleanup

## Copy this to your coding agent

```text
Use $mac-memory-cleanup to inspect macOS memory pressure, review likely high-memory apps and cache-heavy areas, and propose a comprehensive but safe cleanup plan with explicit confirmation before quitting apps or deleting caches.
```

这是一个面向普通用户的 Codex skill，也可以理解为一个给 coding agent 使用的 Mac `内存清理工具`，用于诊断 Mac 内存压力，并提供“尽量安全、可确认、可解释”的全面清理建议。

## 仓库内容

- `mac-memory-cleanup/SKILL.md`：skill 的主说明文件
- `mac-memory-cleanup/scripts/memory_snapshot.py`：用于采集 macOS 内存快照的轻量脚本
- `mac-memory-cleanup/references/macos-memory-guide.md`：内存指标解读与安全建议
- `mac-memory-cleanup/references/cache-cleanup-guide.md`：缓存清理范围与确认提示参考

## 这个 skill 主要解决什么问题

- 判断 Mac 是否真的存在内存压力
- 识别高内存占用应用和浏览器会话
- 处理后台应用与登录项带来的额外负担
- 安全清理用户级缓存，例如 `~/Library/Caches`
- 在执行可能有副作用的操作前，先给出清晰确认提示
- 作为一个偏安全导向的 `内存清理工具`，避免默认采用激进清理方式

## 功能特点

- 面向普通用户，不默认走高风险系统级清理
- 优先做诊断，再给出清理建议
- 支持“全面清理”场景，但范围会控制在更安全的用户侧目录
- 对清缓存、退出应用、删除文件等动作提供确认文案

## 本地验证

```bash
python3 ./mac-memory-cleanup/scripts/memory_snapshot.py
```

说明：

- 上面的命令用于查看当前机器的内存快照与建议清理步骤
- 如果本地已经安装了 Codex 的 skill 校验脚本，也可以按实际安装位置额外执行 `quick_validate.py` 对 skill 结构做校验

## 在 Codex 中本地安装

将 `mac-memory-cleanup` 文件夹复制或软链接到 `~/.codex/skills/` 目录下后，Codex 即可自动发现这个 skill。

## Get started

1. 将 `mac-memory-cleanup` 文件夹放到 `~/.codex/skills/` 目录下。
2. 在 Codex 中确认该 skill 已可用。
3. 复制下面的提示词，直接交给 coding agent 使用。

## 适用场景

这个 skill 适合以下场景：

- Mac 变卡、风扇转快、切应用明显掉帧
- 浏览器标签页过多，怀疑占用太高
- 需要做一次更全面但相对安全的缓存清理
- 希望先由 Codex 分析当前状态，再决定是否执行清理
