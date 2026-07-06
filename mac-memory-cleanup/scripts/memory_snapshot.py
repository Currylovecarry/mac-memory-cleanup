#!/usr/bin/env python3
"""Capture a lightweight macOS memory snapshot for Codex or terminal use."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass


@dataclass
class CommandResult:
    command: list[str]
    ok: bool
    stdout: str
    stderr: str


def run_command(command: list[str]) -> CommandResult:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
    except (FileNotFoundError, PermissionError, OSError) as exc:
        return CommandResult(command, False, "", str(exc))

    return CommandResult(
        command=command,
        ok=completed.returncode == 0,
        stdout=completed.stdout.strip(),
        stderr=completed.stderr.strip(),
    )


def parse_key_value_lines(text: str) -> dict[str, int]:
    values: dict[str, int] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip().strip(".")
        if ":" not in line:
            continue
        key, raw_value = line.split(":", 1)
        match = re.search(r"(-?\d+)", raw_value.replace(",", ""))
        if match:
            values[key.strip()] = int(match.group(1))
    return values


def extract_page_size(vm_stat_output: str) -> int | None:
    match = re.search(r"page size of (\d+) bytes", vm_stat_output)
    return int(match.group(1)) if match else None


def extract_total_bytes(memory_pressure_output: str) -> int | None:
    match = re.search(r"The system has (\d+)", memory_pressure_output)
    return int(match.group(1)) if match else None


def extract_free_percentage(memory_pressure_output: str) -> int | None:
    match = re.search(r"System-wide memory free percentage:\s*(\d+)%", memory_pressure_output)
    return int(match.group(1)) if match else None


def human_bytes(num_bytes: int | None) -> str:
    if num_bytes is None:
        return "unknown"
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(num_bytes)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{num_bytes} B"


def parse_top_processes(text: str, limit: int) -> list[dict[str, str | int | float]]:
    processes: list[dict[str, str | int | float]] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = re.split(r"\s+", line, maxsplit=3)
        if len(parts) != 4:
            continue
        pid, pct_mem, rss_kb, command = parts
        try:
            processes.append(
                {
                    "pid": int(pid),
                    "pct_mem": float(pct_mem),
                    "rss_kb": int(rss_kb),
                    "command": command,
                }
            )
        except ValueError:
            continue
        if len(processes) >= limit:
            break
    return processes


def classify_pressure(free_pct: int | None) -> tuple[str, str]:
    if free_pct is None:
        return ("unknown", "Could not read memory pressure cleanly; inspect the raw command output.")
    if free_pct >= 35:
        return ("healthy", "Memory pressure looks low. Focus on unusually large apps only if the user reports lag.")
    if free_pct >= 20:
        return ("watch", "Memory pressure is moderate. Prefer closing heavy apps or restarting the worst offender.")
    return ("high", "Memory pressure is high. Reduce large apps, browser tabs, containers, or reboot if pressure persists.")


def build_cleanup_plan(severity: str) -> list[dict[str, object]]:
    plan = [
        {
            "action": "Close unneeded browser tabs and windows",
            "risk": "low",
            "confirmation_required": False,
            "why": "Browsers often hold onto the largest share of user memory.",
        },
        {
            "action": "Quit and reopen one unusually heavy app",
            "risk": "medium",
            "confirmation_required": True,
            "why": "Restarting a leaky app can reclaim memory quickly.",
            "confirmation_prompt": "I found a memory-heavy app. Do you want to quit it now and reopen it afterward?",
        },
        {
            "action": "Review login items or background apps you do not need right now",
            "risk": "low",
            "confirmation_required": False,
            "why": "Reducing background load helps ordinary users without deleting data.",
        },
        {
            "action": "Clear browser or app cache if broader cleanup is requested",
            "risk": "medium",
            "confirmation_required": True,
            "why": "Caches can be rebuilt, but sites or apps may reload data after cleanup.",
            "confirmation_prompt": "Do you want to clear browser or app cache now? Some sites or apps may need to reload data afterward.",
        },
        {
            "action": "Clean targeted folders under ~/Library/Caches",
            "risk": "medium",
            "confirmation_required": True,
            "why": "This can free space and remove stale cache data, but apps may rebuild these files on next launch.",
            "confirmation_prompt": "I can clean targeted folders in ~/Library/Caches. Do you want to continue with that cache cleanup?",
        },
    ]

    if severity == "high":
        plan.append(
            {
                "action": "Restart the Mac after targeted cleanup if memory pressure stays high",
                "risk": "medium",
                "confirmation_required": True,
                "why": "A reboot clears stale memory state when lighter steps are not enough.",
                "confirmation_prompt": "Memory pressure still looks high. Do you want to reboot after finishing the safer cleanup steps?",
            }
        )
    return plan


def build_snapshot(limit: int) -> dict[str, object]:
    vm_stat = run_command(["vm_stat"])
    memory_pressure = run_command(["memory_pressure"])
    process_list = run_command(["ps", "-Ao", "pid=,%mem=,rss=,comm=", "-r"])

    vm_values = parse_key_value_lines(vm_stat.stdout) if vm_stat.ok else {}
    pressure_values = parse_key_value_lines(memory_pressure.stdout) if memory_pressure.ok else {}
    page_size = extract_page_size(vm_stat.stdout) if vm_stat.ok else None
    total_bytes = extract_total_bytes(memory_pressure.stdout) if memory_pressure.ok else None
    free_pct = extract_free_percentage(memory_pressure.stdout) if memory_pressure.ok else None

    def pages_to_bytes(key: str) -> int | None:
        if page_size is None or key not in vm_values:
            return None
        return vm_values[key] * page_size

    severity, interpretation = classify_pressure(free_pct)
    top_processes = parse_top_processes(process_list.stdout, limit) if process_list.ok else []
    cleanup_plan = build_cleanup_plan(severity)

    return {
        "severity": severity,
        "interpretation": interpretation,
        "page_size_bytes": page_size,
        "total_memory_bytes": total_bytes,
        "system_free_pct": free_pct,
        "memory": {
            "free_bytes": pages_to_bytes("Pages free"),
            "active_bytes": pages_to_bytes("Pages active"),
            "inactive_bytes": pages_to_bytes("Pages inactive"),
            "wired_bytes": pages_to_bytes("Pages wired down"),
            "compressed_store_bytes": pages_to_bytes("Pages stored in compressor"),
            "compressor_bytes": pages_to_bytes("Pages occupied by compressor"),
            "swapins": pressure_values.get("Swapins", vm_values.get("Swapins")),
            "swapouts": pressure_values.get("Swapouts", vm_values.get("Swapouts")),
            "pageins": pressure_values.get("Pageins", vm_values.get("Pageins")),
            "pageouts": pressure_values.get("Pageouts", vm_values.get("Pageouts")),
        },
        "top_processes": top_processes,
        "cleanup_plan": cleanup_plan,
        "commands": {
            "vm_stat": vm_stat.__dict__,
            "memory_pressure": memory_pressure.__dict__,
            "ps": process_list.__dict__,
        },
    }


def render_text(snapshot: dict[str, object]) -> str:
    memory = snapshot["memory"]
    free_pct = snapshot.get("system_free_pct")
    free_pct_display = f"{free_pct}%" if isinstance(free_pct, int) else "unknown"
    lines = [
        f"Severity: {snapshot['severity']}",
        f"Interpretation: {snapshot['interpretation']}",
        f"Total memory: {human_bytes(snapshot.get('total_memory_bytes'))}",
        f"System free percentage: {free_pct_display}",
        f"Free: {human_bytes(memory.get('free_bytes'))}",
        f"Active: {human_bytes(memory.get('active_bytes'))}",
        f"Inactive: {human_bytes(memory.get('inactive_bytes'))}",
        f"Wired: {human_bytes(memory.get('wired_bytes'))}",
        f"Compressed store: {human_bytes(memory.get('compressed_store_bytes'))}",
        f"Compressor footprint: {human_bytes(memory.get('compressor_bytes'))}",
        f"Swapins: {memory.get('swapins', 'unknown')}",
        f"Swapouts: {memory.get('swapouts', 'unknown')}",
        f"Pageins: {memory.get('pageins', 'unknown')}",
        f"Pageouts: {memory.get('pageouts', 'unknown')}",
        "",
        "Top processes by memory:",
    ]

    top_processes = snapshot["top_processes"]
    if top_processes:
        for process in top_processes:
            rss_bytes = int(process["rss_kb"]) * 1024
            lines.append(
                f"- PID {process['pid']}: {process['command']} | RSS {human_bytes(rss_bytes)} | {process['pct_mem']:.1f}% MEM"
            )
    else:
        lines.append("- Process list unavailable in this environment. See raw ps stderr below if needed.")

    ps_command = snapshot["commands"]["ps"]
    if not ps_command["ok"] and ps_command["stderr"]:
        lines.extend(["", f"ps stderr: {ps_command['stderr']}"])

    lines.extend(["", "Recommended cleanup plan:"])
    for item in snapshot["cleanup_plan"]:
        line = f"- {item['action']} [{item['risk']} risk]: {item['why']}"
        lines.append(line)
        if item.get("confirmation_required"):
            lines.append(f"  Confirmation: {item['confirmation_prompt']}")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture a macOS memory snapshot.")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--top", type=int, default=8, help="Number of processes to include")
    args = parser.parse_args()

    snapshot = build_snapshot(max(1, args.top))
    if args.format == "json":
        print(json.dumps(snapshot, indent=2))
        return
    print(render_text(snapshot))


if __name__ == "__main__":
    main()
