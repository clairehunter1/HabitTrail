# HabitTrail

A lightweight, solo-built CLI to help you track habits with simple plaintext logs. No servers, no accounts — just a tidy folder of daily entries and a few helpful commands.

Why: I wanted a tiny tool to log habits the way I write notes, but with a couple of guardrails: streaks, gentle reminders, and an easy way to chart progress later.

Highlights
- Plain text storage under `.habitrail/`
- Append-only daily logs with timestamps
- Minimal CLI: add, list, streaks (more later)

Install (editable)

    pip install -e .

CLI

    habitrail add water --note "500ml"
    habitrail list --day 2024-08-12
    habitrail streak water

Roadmap (sketch)
- [ ] Core data model (entries, habits)
- [x] CLI: `add`, `list`, `streaks` (list first)
- [ ] Import/export
- [ ] Simple JSON summary
- [ ] Optional reminders (cron-friendly)

License: MIT
