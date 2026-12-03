"""Build a deck with one slide per template layout, to choose layouts from.

    python -m deckbuild.gallery

Writes build/layout-gallery.pptx and renders it. Each slide's title is the layout
name, and each placeholder shows its index, which is what Deck.text() and
Deck.figure(placeholder=...) take.
"""

from pptx.enum.shapes import PP_PLACEHOLDER

from .paths import BUILD
from .render import render
from .slides import FRAME_TYPES, Deck

KIND = {
    PP_PLACEHOLDER.TITLE: "title",
    PP_PLACEHOLDER.CENTER_TITLE: "title",
    PP_PLACEHOLDER.SUBTITLE: "subtitle",
    PP_PLACEHOLDER.BODY: "text",
    PP_PLACEHOLDER.OBJECT: "content",
}


def main():
    deck = Deck(title="SMU template layouts")
    for number, name in enumerate(deck.layouts, start=1):
        builder = deck.slide(name)
        for shape in builder.slide.placeholders:
            fmt = shape.placeholder_format
            if fmt.type in FRAME_TYPES or not shape.has_text_frame:
                continue
            if fmt.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
                shape.text_frame.text = f"{number}. {name}"
            else:
                shape.text_frame.text = f"placeholder {fmt.idx} ({KIND.get(fmt.type, 'content')})"
    target = BUILD / "layout-gallery.pptx"
    deck.save(target)
    print(f"Built {target}")
    render(target, width=1280, cols=5)


if __name__ == "__main__":
    main()
