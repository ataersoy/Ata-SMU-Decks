# Ata-SMU-Decks

PowerPoint decks on SMU's official template, written as Python scripts and built, rendered and checked by tools that an AI agent can run by itself. The repository contains the complete PhD defense deck and a starter for new decks.

The way of working: you tell the agent what a slide should say; it edits the script, builds a real `.pptx`, looks at the rendered slides, fixes what it sees and runs the checks. When you want to take over in PowerPoint, you say "hand off", and the file becomes the source instead of the script. The rules the agent follows are in [AGENTS.md](AGENTS.md).

## Set up a new machine

You need 64-bit Intel or AMD Linux (on Windows, WSL2 with Ubuntu), about 3 GB of disk space and an internet connection. No administrator rights are needed if the system packages below are present.

1. Get the repository. It is private, so log in to GitHub first (`gh auth login`).

   ```bash
   gh repo clone ataersoy/Ata-SMU-Decks
   cd Ata-SMU-Decks
   ```

2. Install the tools. The script checks the machine first and, if a system package is missing, stops and prints the command that installs it.

   ```bash
   bash tools/setup_env.sh
   ```

   It installs everything in `~/.local/share/smu-deck/` and ends by building, rendering and checking a small deck. "Self-test passed" means that the machine is ready. To remove the tools, delete that folder.

3. Build something.

   ```bash
   cd deck
   make                  # the starter deck, 8 slides
   make DECK=defense     # the defense deck, 78 slides, a few minutes the first time
   ```

   The results are in `deck/build/`: `defense.pptx`, `defense.pdf`, and one picture per slide with a contact sheet in `defense/`.

4. Open the repository folder in Claude Code or Codex. Both read the instructions by themselves: Codex reads `AGENTS.md`, and Claude Code reads it through `CLAUDE.md`.

To change the defense deck's content, also clone the dissertation beside this folder, because its text and numbers are the source: `gh repo clone ataersoy/Ata-PhD-Dissertation`.

## Make a new deck

Ask the agent, for example: "Start a new 15-minute deck called group_meeting from the starter. Here is what it should cover: ...". By hand: copy `deck/decks/starter.py` to `deck/decks/group_meeting.py`, edit it, and run `make DECK=group_meeting`. [deck/README.md](deck/README.md) explains how slides are written.

## What is here

| Path | Contents |
| --- | --- |
| `deck/decks/` | The decks: `starter.py`, `defense.py` with its parts, and the `backup_*.py` files |
| `deck/deckbuild/` | The builder, the renderer, the checks and the comparison of two builds |
| `deck/assets/` | Figures and movies the decks use |
| `smu-rules/` | SMU's 2025 PowerPoint template, brand facts, and the defense rules and forms. Never edited. |
| `tools/` | `setup_env.sh` (installer), `build_slide_index.py` (index of old decks), the fonts, and a copy of the `pptx` agent skill |
| `tasks/` | Records of larger pieces of work: plans, decisions, sources |
| `reference/`, `catalog.yaml`, `slide-index.tsv` | A place for old decks, and the index that makes them searchable |

## What is not here

- Old talks, the proposal, posters and other people's decks. Copy the ones you want to reuse into `reference/`; its [README](reference/README.md) says how.
- Changes made to the defense deck in PowerPoint after 2026-12-02. The script builds the deck as of that date.
- The simulation data behind the figures and movies. The finished figures and movies are here, but they cannot be remade from this repository.

## Keep it private

SMU approves its template for faculty and staff use, the defense deck shows unpublished results, and some figures come from published papers. Keep the repository private, or remove these before sharing it. `tools/pptx-skill/` is under the Apache 2.0 licence and the fonts in `tools/fonts/` are under the SIL Open Font License; each folder holds its licence.
