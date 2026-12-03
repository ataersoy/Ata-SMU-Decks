# Build, render and check a deck. Run from deck/.
#
#   make            build, render and check the deck named by DECK
#   make build      write build/$(NAME).pptx from decks/$(DECK).py
#   make render     LibreOffice PDF, one PNG per slide, and a contact sheet
#   make check      file validation and lint (exit code 1 on errors)
#   make gallery    render every layout of the SMU template
#   make snapshot   keep the current build as build/snapshots/$(NAME)_vNN.pptx
#   make compare    what changed since the last snapshot (OLD=file.pptx: since that file)
#
# Toolchain: bash ../tools/setup_env.sh  (installs into ~/.local/share/smu-deck)

DECK   ?= starter
NAME   := $(subst _,-,$(DECK))
SMU_DECK_PREFIX ?= $(HOME)/.local/share/smu-deck
PYTHON := $(SMU_DECK_PREFIX)/venv/bin/python
PPTX   := build/$(NAME).pptx

.PHONY: all build render check gallery snapshot compare

all: build render check

build:
	$(PYTHON) -m decks.$(DECK)

render:
	$(PYTHON) -m deckbuild.render $(PPTX)

check:
	$(PYTHON) -m deckbuild.check $(PPTX)

gallery:
	$(PYTHON) -m deckbuild.gallery

snapshot:
	@mkdir -p build/snapshots
	@n=$$(ls build/snapshots/$(NAME)_v*.pptx 2>/dev/null | wc -l); \
	v=$$(printf '%02d' $$((n + 1))); \
	cp $(PPTX) build/snapshots/$(NAME)_v$$v.pptx; \
	cp build/$(NAME).pdf build/snapshots/$(NAME)_v$$v.pdf; \
	echo "Saved build/snapshots/$(NAME)_v$$v.pptx and .pdf"

OLD ?= $(lastword $(sort $(wildcard build/snapshots/$(NAME)_v*.pptx)))
compare:
	@test -n "$(OLD)" || { echo "No snapshot of $(NAME) yet; run make snapshot, or give OLD=file.pptx"; exit 1; }
	@echo "Compared with $(OLD):"
	@$(PYTHON) -m deckbuild.compare "$(OLD)" $(PPTX) || true
