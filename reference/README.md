# Old decks and other source material

Put old PowerPoint decks, posters and similar files here, for example `reference/2026-03_Conference/My talk.pptx`. Git ignores everything in this folder except this file, because decks are large.

Give each deck an entry in `catalog.yaml` and run `python3 -I tools/build_slide_index.py` from the repository root. Then:

- `grep -i <word> slide-index.tsv` finds a slide by its text.
- `python -m deckbuild.media list <id>` and `frames <id> <slide>` (from `deck/`) show the movies in it, and `media.from_deck("<id>", <slide>)` reuses one in a new deck.

These files are read only: copy what you need out of them, never change them.
