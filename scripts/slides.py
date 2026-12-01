"""Read the deck out of ``slides/*.md``.

The markdown files are the source of truth for every word that appears on a
slide — heads, sub-heads, captions, column text and speaker notes. This module
only parses them; it draws nothing and decides nothing.

Format of one slide file::

    ---
    kind: figure
    figure: eye_04_cohens_d
    caption: densities from the two calibration runs
    ---

    # The head, drawn on the figure itself

    > the grey sub-head under it

    ## Notes

    Everything after `## Notes` is the speaker note.

`## Something {teal}` opens a column on a ``kind: columns`` slide; the brace is
the colour and may be omitted.

    from slides import load
    for slide in load():
        print(slide.number, slide.kind, slide.head)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLIDES = HERE.parent / "slides"

#: Colour words usable in a column heading, resolved by the renderer.
COLOURS = ("blue", "blue_d", "ink", "grey", "teal", "coral", "amber", "violet")


@dataclass
class Column:
    head: str
    colour: str
    body: str


@dataclass
class Slide:
    number: int
    path: Path
    kind: str
    meta: dict[str, str]
    #: One entry per ``#`` line — a multi-panel figure declares one head per panel.
    heads: list[list[str]] = field(default_factory=list)
    notes: str = ""
    columns: list[Column] = field(default_factory=list)

    @property
    def head(self) -> str:
        return self.heads[0][0] if self.heads else ""

    @property
    def sub(self) -> str:
        return self.heads[0][1] if self.heads else ""

    @property
    def head_block(self) -> str:
        """Every ``#`` line, joined — a title or a statement reads as one block."""
        return "\n".join(h[0] for h in self.heads if h[0])

    @property
    def sub_block(self) -> str:
        return "\n".join(h[1] for h in self.heads if h[1])

    @property
    def figure(self) -> str:
        return self.meta.get("figure", "")

    @property
    def image(self) -> str:
        return self.meta.get("image", "")

    @property
    def movie(self) -> str:
        return self.meta.get("movie", "")

    @property
    def caption(self) -> str:
        return self.meta.get("caption", "")

    @property
    def chrome(self) -> bool:
        """True when the figure carries no head of its own and the slide draws one."""
        return self.meta.get("chrome", "").lower() in ("1", "true", "yes")

    @property
    def annexe(self) -> bool:
        """True for a page bound in after the talk and not counted as part of it."""
        return self.meta.get("annexe", "").lower() in ("1", "true", "yes")


def _front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    _, block, body = text.split("---", 2)
    meta: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            key, value = line.split(":", 1)
            value = value.strip()
            # A value may be quoted so it can contain a colon; the quotes are syntax.
            if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            meta[key.strip()] = value
    return meta, body


#: An HTML comment, possibly spanning lines. A markdown file is a text file people
#: edit, and the way anybody parks a paragraph they are not sure about is to wrap it
#: in ``<!-- -->``. Without this, the ``#`` line inside such a block is correctly
#: ignored — it no longer starts its line — while the ``>`` lines under it are not, so
#: they silently glue themselves onto the sub-head of the head **above** the block,
#: trailing arrow and all. Commenting a panel out has to remove it, not move it.
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)


def parse(path: Path) -> Slide:
    meta, body = _front_matter(_COMMENT.sub("", path.read_text(encoding="utf-8")))
    slide = Slide(number=0, path=path, kind=meta.get("kind", "figure"), meta=meta)

    section, buffer, column = "body", [], None

    def flush() -> None:
        nonlocal buffer
        text = "\n".join(buffer).strip("\n")
        if section == "notes":
            slide.notes = text.strip()
        elif column is not None:
            column.body = text.strip("\n")
        buffer = []

    for line in body.splitlines():
        if line.startswith("## "):
            flush()
            label = line[3:].strip()
            if label.lower() == "notes":
                section, column = "notes", None
                continue
            match = re.match(r"^(.*?)\s*\{(\w+)\}\s*$", label)
            head, colour = (
                (match.group(1), match.group(2)) if match else (label, "blue")
            )
            column = Column(head=head.strip(), colour=colour, body="")
            slide.columns.append(column)
            section = "column"
            continue
        if section == "body" and line.startswith("# "):
            slide.heads.append([line[2:].strip(), ""])
            continue
        if section == "body" and line.startswith("> "):
            if not slide.heads:
                slide.heads.append(["", ""])
            current = slide.heads[-1]
            current[1] = (current[1] + "\n" + line[2:].strip()).strip()
            continue
        buffer.append(line)
    flush()
    return slide


def load() -> list[Slide]:
    """Every slide, in file-name order, numbered by where it lands.

    The digits a file name starts with are an **ordering key**, not a page number.
    Treating them as the page number meant that inserting one slide renamed every
    file after it — so a slide can be called ``07a_no_face.md`` and simply sort
    between ``07`` and ``08``. ``number`` is then the position in the built deck,
    which is what it was always meant to say.
    """
    files = sorted(SLIDES.glob("*.md"))
    if not files:
        raise SystemExit(f"no slides under {SLIDES}")
    deck = [parse(path) for path in files]
    for position, slide in enumerate(deck, start=1):
        slide.number = position
    return deck


def heads() -> dict[str, list[list[str]]]:
    """``{figure name: [[head, sub], ...]}`` — what a figure draws on itself.

    One entry per ``#`` line of the slide, so a three-panel figure declares three
    heads in the order the panels are drawn.
    """
    table: dict[str, list[list[str]]] = {}
    for slide in load():
        if slide.figure and not slide.chrome:
            table[slide.figure] = slide.heads
    return table


def metas() -> dict[str, dict[str, str]]:
    """``{figure name: front matter}`` — the rest of what a slide declares.

    :func:`heads` hands a figure its title; this hands it the fields that are *also*
    words on the slide but are not ``#`` lines. A sub-part slide that carries its own
    content draws its own nav rail, and the rail says ``EYE STATUS`` and ``A.1`` — so
    ``parent`` and ``step`` have to reach the figure, and they have to reach it from the
    markdown like every other word in this deck rather than being retyped in Python.
    """
    return {slide.figure: slide.meta for slide in load() if slide.figure}
