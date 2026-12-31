---
name: impeccable-review
description: "Harden, audit, polish or clarify an existing interface before people use it: edge cases, touch and keyboard, contrast, small screens, wording. For tools and dashboards, not for new visual designs."
license: Apache-2.0
---
# Impeccable, review playbooks only

Six instruction files from [pbakaus/impeccable](https://github.com/pbakaus/impeccable) v4.13.22 (Apache-2.0, see `LICENSE` and `NOTICE.md`).
Changed from the original: this SKILL.md is new and short, and the engine in `scripts/` and all other playbooks are left out. The six files are unmodified.

1. Read `reference/craft-floor.md` before any edit to an interface.
2. Read the playbook for the request:
   - `reference/harden.md`: errors, edge cases, interrupted actions
   - `reference/audit.md`: accessibility, performance, small screens
   - `reference/polish.md`: final pass before showing it
   - `reference/clarify.md`: labels and messages
   - `reference/operate.md`: tools and dashboards
3. The files mention commands such as `scripts/impeccable shot`. That engine is not installed: skip those commands, take screenshots with Playwright, and don't download the engine without asking.
4. Refinement preserves: keep the existing identity, behaviour and text unless asked. The project's own rules win.
