"""Render the built deck to PNGs, to see it without PowerPoint.

There is no office suite on the reference box, so the only way to check that
nothing overflows or collides is to re-draw each slide from the shape tree. It
is a proof sheet, not a renderer: text is not wrapped and a video shows as its
poster with a play mark.

    uv run render preview
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
from pptx import Presentation

ROOT = Path(__file__).resolve().parent
DECK = ROOT.parent / "build" / "AssistedCulling-Eye_Status-Blur-2026.pptx"
OUT = ROOT.parent / "build" / "preview"
EMU = 914400.0

# The proof sheet draws the deck's own type, so it needs the deck's own fonts —
# `style` registers them, and importing it is cheaper than repeating the loop.
sys.path.insert(0, str(ROOT / "figures"))
import style  # noqa: E402,F401


def draw(slide, index: int, width: float, height: float):
    fig, ax = plt.subplots(figsize=(width, height), dpi=110)
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.set_axis_off()
    # zorder -1: an AxesImage also defaults to 0, and a patch to 1 — without this the
    # background rectangle paints over every picture on the slide.
    ax.add_patch(Rectangle((0, 0), width, height, facecolor="white", edgecolor="#cccccc", lw=1,
                           zorder=-1))
    for shape in slide.shapes:
        left, top = shape.left / EMU, shape.top / EMU
        w, h = shape.width / EMU, shape.height / EMU
        if shape.__class__.__name__ in ("Picture", "Movie"):
            try:
                ax.imshow(Image.open(io.BytesIO(shape.image.blob)),
                          extent=(left, left + w, top + h, top))
                if shape.__class__.__name__ == "Movie":
                    ax.add_patch(Rectangle((left, top), w, h, fill=False, ec="#0055B8", lw=2))
                    ax.text(left + w / 2, top + h / 2, "▶", ha="center", va="center",
                            fontsize=26, color="#0055B8")
            except Exception:
                ax.add_patch(Rectangle((left, top), w, h, facecolor="#eef3f9", lw=0))
                ax.text(left + w / 2, top + h / 2, f"[{shape.__class__.__name__}]",
                        ha="center", va="center", fontsize=9, color="#0055B8")
            continue
        if not shape.has_text_frame or not shape.text_frame.text.strip():
            if getattr(shape, "fill", None) is not None:
                ax.add_patch(Rectangle((left, top), w, max(h, 0.03), facecolor="#0055B8", lw=0))
            continue
        for order, para in enumerate(shape.text_frame.paragraphs):
            if not para.runs:
                continue
            run = para.runs[0]
            size = (run.font.size.pt if run.font.size else 12) * 0.92
            colour = "#1B1F24"
            if run.font.color and run.font.color.type is not None:
                try:
                    colour = f"#{run.font.color.rgb}"
                except Exception:
                    pass
            offset = order * (size / 72) * 1.45
            ax.text(left + 0.02, top + 0.05 + offset + size / 145, para.text, fontsize=size,
                    color=colour, va="top", ha="left",
                    # Family *lists*, so the fallback still catches the arrows neither
                    # of the deck's two faces ships — and the head family named as
                    # `Maven Pro` rather than its medium cut, because only the plain
                    # name carries a bold, which is what a bold run wants here.
                    fontfamily=([style.HEAD, style.FALLBACK] if (run.font.bold and size > 14)
                                else style.REGULAR),
                    fontweight="bold" if run.font.bold else "normal")
    ax.text(width - 0.06, height - 0.04, f"#{index}", ha="right", va="bottom", fontsize=7,
            color="#bbbbbb")
    return fig


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    deck = Presentation(str(DECK))
    width, height = deck.slide_width / EMU, deck.slide_height / EMU
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    last = int(sys.argv[3]) if len(sys.argv) > 3 else len(deck.slides._sldIdLst)
    sheets, page = [], []
    for index, slide in enumerate(deck.slides, start=1):
        if not (first <= index <= last):
            continue
        fig = draw(slide, index, width, height)
        target = OUT / f"slide_{index:02d}.png"
        fig.savefig(target, bbox_inches="tight", pad_inches=0.02)
        plt.close(fig)
        page.append(target)
        if len(page) == 6:
            sheets.append(page)
            page = []
    if page:
        sheets.append(page)
    for k, group in enumerate(sheets, start=1):
        fig, axes = plt.subplots(3, 2, figsize=(15, 9), dpi=100)
        for ax, path in zip(axes.ravel(), group):
            ax.imshow(Image.open(path))
            ax.set_axis_off()
        for ax in axes.ravel()[len(group):]:
            ax.set_axis_off()
        fig.subplots_adjust(wspace=0.02, hspace=0.04)
        fig.savefig(OUT / f"sheet_{k:02d}.png", bbox_inches="tight", pad_inches=0.05)
        plt.close(fig)
    print(f"{last - first + 1} slides → {OUT}")


if __name__ == "__main__":
    main()
