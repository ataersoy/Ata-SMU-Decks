# Where this folder comes from

An unmodified copy of Anthropic's `pptx` agent skill, taken on 2026-12-03 from the copy that Claude Code syncs to `~/.claude/skills/synced/`. Its licence is Apache 2.0 (`LICENSE.txt`). Only this file was added.

It is kept here so that the deck tools work on any machine and with any agent. `deckbuild/check.py` runs `scripts/office/validate.py` and `scripts/slide_text.py`. For targeted edits to a deck that was handed off, follow "Editing existing decks and templates" in `SKILL.md`.

Do not use its sections on creating decks with `pptxgenjs`, on color palettes or on type sizes here: this repository builds on SMU's template with `deckbuild`, and the slide rules in `AGENTS.md` apply.

To update it, replace the folder's contents with a newer copy, keep this file with the new date, and run `bash tools/setup_env.sh --test` and `make DECK=defense` in `deck/`.
