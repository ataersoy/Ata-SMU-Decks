# Ata-PhD-Defense

Source material for the PhD defense presentation: an in-person defense on **Thu 2026-12-03**, with a **45-minute** talk. Rules, forms, deadlines and template links: [smu-rules/SMU-defense-rules.md](smu-rules/SMU-defense-rules.md).

| Folder | Contents |
|---|---|
| `talks/` | Conference talks: ASME 2024, ICHMT 2024, MNHMT 2024, ITherm 2025 (two versions), ASTFE 2026 (molecular dynamics) |
| `proposal/` | Proposal / oral qualifying exam deck, 2025-05-09 |
| `posters/` | GRC 2025 poster |
| `reference/` | Other ME students' decks: a proposal (Cagatay Duygu) and a dissertation defense (Gokhan Kararsiz, 2024); Prof. Beskok's ASTFE 2025 keynote and 2023 Gordon talk |
| `smu-rules/` | Moody Dissertation Guide 2026–27, ME PhD rubric, Lyle Report form, rules summary, SMU's 2025 PowerPoint template |
| `deck/` | The defense deck: build scripts, slide sources, assets and build output. See [deck/README.md](deck/README.md). |
| `tools/` | `build_slide_index.py` (slide index) and `setup_env.sh` (installs the deck toolchain) |
| `prep/` | Question-period preparation: [committee-questions.md](prep/committee-questions.md) (likely questions with answer sketches) and [literature-map.md](prep/literature-map.md) (papers, claims and figures by part of the talk). Rules in [AGENTS.md](AGENTS.md). |

## Building the deck

The deck is a PowerPoint file built on SMU's template by the scripts in `deck/`. Run `bash tools/setup_env.sh` once, then `make` in `deck/`. [deck/README.md](deck/README.md) explains the outputs, how slides are written and what the checks cover. [AGENTS.md](AGENTS.md) holds the rules agents follow here.

## Finding material

- [catalog.yaml](catalog.yaml): every file with its id, path, event, date, slide count, a summary and keywords.
- [slide-index.tsv](slide-index.tsv): one row per slide (`id`, `slide`, `title`, `snippet`). Search it to find a slide by content, e.g. `grep -i onsager slide-index.tsv`.
- After adding, moving or removing a deck, update its `catalog.yaml` entry and rebuild the index with `python3 -I tools/build_slide_index.py`. The script warns about decks missing from the catalog and catalog paths that no longer exist.
