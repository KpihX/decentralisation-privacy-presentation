"""Assemble the Muffliato PPTX with native OOXML on-click progressive animations
and perpetual looping embedded MP4 videos.

Follows culling-presentation doctrine:
  - 100% English, zero text walls, visual-first editorial light palette
  - Click-by-click progressive reveals (<p:timing> Entrance animations)
  - Embedded looping MP4 videos (repeatCount="indefinite")
  - Separate numbering: 1..14 for main talk (7 slides for Act III Muffliato), A1..A5 for compact proof annexes
"""
from __future__ import annotations

from functools import lru_cache
import re
import sys
from io import BytesIO
from pathlib import Path
from lxml import etree
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from slides import Slide, load  # noqa: E402

FIGS = ROOT.parent / "build" / "figs"
ANIM = ROOT.parent / "build" / "anim"
TARGET = ROOT.parent / "build" / "Decentralisation_Privacy_Presentation.pptx"

PALETTE = {
    "blue": RGBColor(0x00, 0x55, 0xB8),
    "blue_d": RGBColor(0x00, 0x39, 0x7D),
    "blue_p": RGBColor(0xD6, 0xE4, 0xF5),
    "blue_l": RGBColor(0x5B, 0x9B, 0xD9),
    "ink": RGBColor(0x1B, 0x1F, 0x24),
    "grey": RGBColor(0x58, 0x59, 0x5B),
    "grey_l": RGBColor(0x9A, 0xA0, 0xA6),
    "coral": RGBColor(0xD6, 0x45, 0x50),
    "amber": RGBColor(0xE8, 0xA3, 0x3D),
    "teal": RGBColor(0x0E, 0x93, 0x84),
    "violet": RGBColor(0x7A, 0x5E, 0xA8),
    "paper": RGBColor(0xFF, 0xFF, 0xFF),
}
BLUE, BLUE_D, INK, GREY, GREY_L, PAPER = (
    PALETTE[k] for k in ("blue", "blue_d", "ink", "grey", "grey_l", "paper")
)

HEAD, BODY = "Maven Pro", "Roboto"
BOX_FIG = (Inches(0.42), Inches(1.06), Inches(9.16), Inches(4.02))
BOX_VID_LEFT = (Inches(0.36), Inches(1.16), Inches(5.64), Inches(3.17))
BOX_STEP_RIGHT = (Inches(6.14), Inches(1.04), Inches(3.50), Inches(4.04))
_TOKEN = re.compile(r"(\*\*.+?\*\*|_\{[^}]+\}|\^\{[^}]+\})", re.DOTALL)
INTRO_PANEL = RGBColor(0xF2, 0xF6, 0xFB)

# -------------------------------------------------------------------------
# OOXML Native Animation Primitives
# -------------------------------------------------------------------------
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

def add_onclick_appear_animations(slide, shape_groups: list[list[int]]) -> None:
    """Attach native PowerPoint/Impress on-click Appear animations to groups of shape IDs.
    Each element of `shape_groups` is a list of shape_ids revealed together on ONE click.
    """
    if not shape_groups:
        return

    sld = slide._element
    # Remove existing timing if any
    for existing in sld.findall(f"{{{P_NS}}}timing"):
        sld.remove(existing)

    id_counter = [2]
    def next_id() -> int:
        val = id_counter[0]
        id_counter[0] += 1
        return val

    click_pars_xml = []
    for click_idx, spids in enumerate(shape_groups):
        inner_effects = []
        for sp_idx, spid in enumerate(spids):
            delay_attr = 'delay="0"' if sp_idx == 0 else 'delay="0"'
            node_type = "clickEffect" if sp_idx == 0 else "withEffect"
            inner_effects.append(f"""
                <p:par>
                  <p:cTn id="{next_id()}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">
                    <p:stCondLst><p:cond {delay_attr}/></p:stCondLst>
                    <p:childTnLst>
                      <p:set>
                        <p:cBhvr>
                          <p:cTn id="{next_id()}" dur="1" fill="hold">
                            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                          </p:cTn>
                          <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                          <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                        </p:cBhvr>
                        <p:to><p:strVal val="visible"/></p:to>
                      </p:set>
                    </p:childTnLst>
                  </p:cTn>
                </p:par>
            """)
        click_pars_xml.append(f"""
            <p:par>
              <p:cTn id="{next_id()}" fill="hold">
                <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="{next_id()}" fill="hold">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        {"".join(inner_effects)}
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>
        """)

    timing_xml = f"""
    <p:timing xmlns:p="{P_NS}">
      <p:tnLst>
        <p:par>
          <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
            <p:childTnLst>
              <p:seq concurrent="1" nextAc="seek">
                <p:cTn id="{next_id()}" dur="indefinite" nodeType="mainSeq">
                  <p:childTnLst>
                    {"".join(click_pars_xml)}
                  </p:childTnLst>
                </p:cTn>
                <p:prevCondLst>
                  <p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:prevCondLst>
                <p:nextCondLst>
                  <p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:nextCondLst>
              </p:seq>
            </p:childTnLst>
          </p:cTn>
        </p:par>
      </p:tnLst>
    </p:timing>
    """
    sld.append(parse_xml(timing_xml))


def add_video_and_onclick_animations(slide, movie_shape_id: int, shape_groups: list[list[int]]) -> None:
    """Combine perpetual auto-looping MP4 playback with independent on-click Appear reveals."""
    sld = slide._element
    for existing in sld.findall(f"{{{P_NS}}}timing"):
        sld.remove(existing)

    id_counter = [2]
    def next_id() -> int:
        val = id_counter[0]
        id_counter[0] += 1
        return val

    click_pars_xml = []
    for spids in shape_groups:
        inner_effects = []
        for sp_idx, spid in enumerate(spids):
            node_type = "clickEffect" if sp_idx == 0 else "withEffect"
            inner_effects.append(f"""
                <p:par>
                  <p:cTn id="{next_id()}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">
                    <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                    <p:childTnLst>
                      <p:set>
                        <p:cBhvr>
                          <p:cTn id="{next_id()}" dur="1" fill="hold">
                            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                          </p:cTn>
                          <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                          <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                        </p:cBhvr>
                        <p:to><p:strVal val="visible"/></p:to>
                      </p:set>
                    </p:childTnLst>
                  </p:cTn>
                </p:par>
            """)
        click_pars_xml.append(f"""
            <p:par>
              <p:cTn id="{next_id()}" fill="hold">
                <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="{next_id()}" fill="hold">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        {"".join(inner_effects)}
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>
        """)

    seq_xml = ""
    if click_pars_xml:
        seq_xml = f"""
              <p:seq concurrent="1" nextAc="seek">
                <p:cTn id="{next_id()}" dur="indefinite" nodeType="mainSeq">
                  <p:childTnLst>
                    {"".join(click_pars_xml)}
                  </p:childTnLst>
                </p:cTn>
                <p:prevCondLst>
                  <p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:prevCondLst>
                <p:nextCondLst>
                  <p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:nextCondLst>
              </p:seq>
        """

    video_xml = f"""
              <p:video>
                <p:cMediaNode mute="1" vol="0">
                  <p:cTn id="{next_id()}" dur="indefinite" repeatCount="indefinite" fill="hold">
                    <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                  </p:cTn>
                  <p:tgtEl><p:spTgt spid="{movie_shape_id}"/></p:tgtEl>
                </p:cMediaNode>
              </p:video>
    """

    timing_xml = f"""
    <p:timing xmlns:p="{P_NS}">
      <p:tnLst>
        <p:par>
          <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
            <p:childTnLst>
              {seq_xml}
              {video_xml}
            </p:childTnLst>
          </p:cTn>
        </p:par>
      </p:tnLst>
    </p:timing>
    """
    sld.append(parse_xml(timing_xml))


def add_progressive_video_clicks(slide, stages: list[tuple[list[int], int]]) -> None:
    """Attach multi-stage on-click reveals where each click reveals a group of shapes
    AND simultaneously starts looping its embedded MP4 video."""
    sld = slide._element
    for existing in sld.findall(f"{{{P_NS}}}timing"):
        sld.remove(existing)

    id_counter = [2]
    def next_id() -> int:
        val = id_counter[0]
        id_counter[0] += 1
        return val

    click_pars_xml = []
    for spids, movie_spid in stages:
        inner_effects = []
        for sp_idx, spid in enumerate(spids):
            node_type = "clickEffect" if sp_idx == 0 else "withEffect"
            inner_effects.append(f"""
                <p:par>
                  <p:cTn id="{next_id()}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">
                    <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                    <p:childTnLst>
                      <p:set>
                        <p:cBhvr>
                          <p:cTn id="{next_id()}" dur="1" fill="hold">
                            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                          </p:cTn>
                          <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                          <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                        </p:cBhvr>
                        <p:to><p:strVal val="visible"/></p:to>
                      </p:set>
                    </p:childTnLst>
                  </p:cTn>
                </p:par>
            """)
        # Start looping the stage's MP4 simultaneously with the click reveal
        inner_effects.append(f"""
                <p:par>
                  <p:cTn id="{next_id()}" fill="hold" nodeType="withEffect">
                    <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                    <p:childTnLst>
                      <p:video>
                        <p:cMediaNode mute="1" vol="0">
                          <p:cTn id="{next_id()}" dur="indefinite" repeatCount="indefinite" fill="hold">
                            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                          </p:cTn>
                          <p:tgtEl><p:spTgt spid="{movie_spid}"/></p:tgtEl>
                        </p:cMediaNode>
                      </p:video>
                    </p:childTnLst>
                  </p:cTn>
                </p:par>
        """)
        click_pars_xml.append(f"""
            <p:par>
              <p:cTn id="{next_id()}" fill="hold">
                <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="{next_id()}" fill="hold">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        {"".join(inner_effects)}
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>
        """)

    timing_xml = f"""
    <p:timing xmlns:p="{P_NS}">
      <p:tnLst>
        <p:par>
          <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
            <p:childTnLst>
              <p:seq concurrent="1" nextAc="seek">
                <p:cTn id="{next_id()}" dur="indefinite" nodeType="mainSeq">
                  <p:childTnLst>
                    {"".join(click_pars_xml)}
                  </p:childTnLst>
                </p:cTn>
                <p:prevCondLst>
                  <p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:prevCondLst>
                <p:nextCondLst>
                  <p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>
                </p:nextCondLst>
              </p:seq>
            </p:childTnLst>
          </p:cTn>
        </p:par>
      </p:tnLst>
    </p:timing>
    """
    sld.append(parse_xml(timing_xml))


def set_movie_autoplay_loop(slide, movie_shape_id: int) -> None:
    """Patch slide timing so an embedded MP4 auto-plays immediately and loops perpetually."""
    add_video_and_onclick_animations(slide, movie_shape_id, [])


# -------------------------------------------------------------------------
# Drawing Helpers
# -------------------------------------------------------------------------
def set_bg(page, colour=PAPER):
    bg = page.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = colour

def textbox(slide, left, top, width, height, text, *, size=14, colour=INK, font=BODY,
            bold=False, align=PP_ALIGN.LEFT, spacing=1.05):
    box = slide.shapes.add_textbox(left, top, width, height)
    frame = box.text_frame
    frame.word_wrap = True
    for k, line in enumerate(text.split("\n")):
        para = frame.paragraphs[0] if k == 0 else frame.add_paragraph()
        para.alignment = align
        para.line_spacing = spacing
        for piece in _TOKEN.split(line):
            if not piece:
                continue
            run = para.add_run()
            run.font.size = Pt(size)
            run.font.name = font
            run.font.color.rgb = colour
            if piece.startswith("**") and piece.endswith("**"):
                run.text = piece[2:-2]
                run.font.bold = True
            elif piece.startswith("_{") and piece.endswith("}"):
                run.text = piece[2:-1]
                run.font.bold = bold
                run.font._element.set("baseline", "-25000")
            elif piece.startswith("^{") and piece.endswith("}"):
                run.text = piece[2:-1]
                run.font.bold = bold
                run.font._element.set("baseline", "30000")
            else:
                run.text = piece
                run.font.bold = bold
    return box

def rule(slide, left, top, width, colour=BLUE, height=Inches(0.045)):
    bar = slide.shapes.add_textbox(left, top, width, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = colour
    bar.line.fill.background()
    return bar

def fit(path: Path, box, anchor: str = "top") -> tuple[int, int, int, int]:
    left, top, width, height = box
    iw, ih = Image.open(path).size
    scale = min(width / iw, height / ih)
    w, h = int(iw * scale), int(ih * scale)
    offset = 0 if anchor == "top" else int((height - h) / 2)
    return int(left + (width - w) / 2), int(top + offset), w, h


# -------------------------------------------------------------------------
# Slide Builders
# -------------------------------------------------------------------------
def kind_title(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    rule(page, Inches(0.55), Inches(1.25), Inches(1.4), BLUE, Inches(0.07))
    textbox(page, Inches(0.55), Inches(1.50), Inches(8.9), Inches(1.2), slide.head_block,
            size=36, colour=INK, font=HEAD, bold=True)
    textbox(page, Inches(0.55), Inches(2.75), Inches(8.9), Inches(0.7), slide.sub_block,
            size=16, colour=BLUE)
    rule(page, Inches(0.55), Inches(3.45), Inches(8.9), PALETTE["blue_p"], Inches(0.02))
    body = slide.columns[0].body if slide.columns else ""
    textbox(page, Inches(0.55), Inches(3.85), Inches(8.9), Inches(1.0), body,
            size=12, colour=GREY, spacing=1.35)
    return page, 0

def kind_section(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    movie_left = slide.meta.get("movie_left", "")
    movie_right = slide.meta.get("movie_right", "")
    if movie_left and movie_right:
        # Column 1 (visible immediately): Act III editorial title
        textbox(page, Inches(0.36), Inches(0.95), Inches(1.2), Inches(0.90),
                slide.meta.get("number", ""), size=48, colour=PALETTE["blue_l"], font=HEAD, bold=True)
        textbox(page, Inches(0.36), Inches(1.85), Inches(2.68), Inches(1.60), slide.head,
                size=20.5, colour=INK, font=HEAD, bold=True, spacing=1.14)
        rule(page, Inches(0.36), Inches(3.58), Inches(1.25), BLUE, Inches(0.05))
        textbox(page, Inches(0.36), Inches(3.78), Inches(2.68), Inches(0.85), slide.sub,
                size=11.0, colour=GREY, spacing=1.3)

        # Column 2 (Click 1): Act II Ring + Fixed-Graph Random-Walk Token (animated GIF — zero overlay bug!)
        gif_l = ANIM / f"{movie_left}.gif"
        if not gif_l.exists():
            raise SystemExit(f"Missing section left animation: {gif_l}")
        ll, lt, lw, lh = fit(gif_l, (Inches(3.14), Inches(0.32), Inches(2.86), Inches(4.72)), anchor="centre")
        vid_l = page.shapes.add_picture(str(gif_l), ll, lt, lw, lh)

        # Bridge arrow + labels between Col 2 and Col 3 (Click 2)
        arr = page.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.08), Inches(2.48),
                                    Inches(0.56), Inches(0.34))
        arr.fill.solid()
        arr.fill.fore_color.rgb = BLUE
        arr.line.fill.background()
        lbl_top = textbox(page, Inches(5.96), Inches(1.84), Inches(0.82), Inches(0.58),
                          "Sequential\n↓\nParallel", size=7.8, colour=BLUE_D, font=HEAD,
                          bold=True, align=PP_ALIGN.CENTER, spacing=1.05)
        lbl_bot = textbox(page, Inches(5.96), Inches(2.90), Inches(0.82), Inches(0.58),
                          "Static\n↓\nDynamic", size=7.8, colour=PALETTE["teal"], font=HEAD,
                          bold=True, align=PP_ALIGN.CENTER, spacing=1.05)

        # Column 3 (Click 2): Act III Muffliato Parallel Dynamic Graph (animated GIF — zero overlay bug!)
        gif_r = ANIM / f"{movie_right}.gif"
        if not gif_r.exists():
            raise SystemExit(f"Missing section right animation: {gif_r}")
        rl, rt, rw, rh = fit(gif_r, (Inches(6.78), Inches(0.32), Inches(2.94), Inches(4.72)), anchor="centre")
        vid_r = page.shapes.add_picture(str(gif_r), rl, rt, rw, rh)

        add_onclick_appear_animations(page, [
            [vid_l.shape_id],
            [arr.shape_id, lbl_top.shape_id, lbl_bot.shape_id, vid_r.shape_id],
        ])
        textbox(page, Inches(7.35), Inches(5.16), Inches(2.25), Inches(0.32),
                "2 animations · 2 clicks", size=8.5, colour=PALETTE["teal"], align=PP_ALIGN.RIGHT)
        return page, 2

    if slide.movie:
        textbox(page, Inches(0.48), Inches(1.10), Inches(1.3), Inches(0.95),
                slide.meta.get("number", ""), size=50, colour=PALETTE["blue_l"], font=HEAD, bold=True)
        textbox(page, Inches(0.48), Inches(2.02), Inches(3.45), Inches(1.45), slide.head,
                size=22.5, colour=INK, font=HEAD, bold=True, spacing=1.15)
        rule(page, Inches(0.48), Inches(3.64), Inches(1.45), BLUE, Inches(0.05))
        textbox(page, Inches(0.48), Inches(3.84), Inches(3.45), Inches(0.75), slide.sub,
                size=12.0, colour=GREY, spacing=1.3)
        tagline = slide.meta.get("tagline", "")
        if tagline:
            textbox(page, Inches(0.48), Inches(4.42), Inches(3.45), Inches(0.75), tagline,
                    size=10.5, colour=BLUE_D, spacing=1.3)

        mp4_path = ANIM / f"{slide.movie}.mp4"
        poster_path = ANIM / f"{slide.movie}.png"
        if not mp4_path.exists() or not poster_path.exists():
            raise SystemExit(f"Missing section animation: {mp4_path}")
        left, top, w, h = fit(poster_path, (Inches(4.02), Inches(0.45), Inches(5.68), Inches(4.55)), anchor="centre")
        movie_shape = page.shapes.add_movie(
            str(mp4_path), left, top, w, h,
            poster_frame_image=str(poster_path), mime_type="video/mp4"
        )
        set_movie_autoplay_loop(page, movie_shape.shape_id)
        textbox(page, Inches(7.80), Inches(5.16), Inches(1.78), Inches(0.32),
                "MP4 loop", size=8.5, colour=PALETTE["teal"], align=PP_ALIGN.RIGHT)
        return page, 0

    textbox(page, Inches(0.6), Inches(1.65), Inches(1.3), Inches(1.0),
            slide.meta.get("number", ""), size=54, colour=PALETTE["blue_l"], font=HEAD, bold=True)
    textbox(page, Inches(1.95), Inches(1.75), Inches(7.5), Inches(1.2), slide.head,
            size=28, colour=INK, font=HEAD, bold=True, spacing=1.12)
    rule(page, Inches(1.95), Inches(3.02), Inches(1.8), BLUE, Inches(0.05))
    textbox(page, Inches(1.95), Inches(3.22), Inches(7.4), Inches(1.5), slide.sub,
            size=14, colour=GREY, spacing=1.4)
    return page, 0

def kind_statement(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.8), Inches(1.45), Inches(8.4), Inches(1.8), slide.head_block,
            size=28, colour=INK, font=HEAD, bold=True, spacing=1.25)
    rule(page, Inches(0.8), Inches(3.30), Inches(1.4), BLUE, Inches(0.06))
    if slide.sub_block:
        textbox(page, Inches(0.8), Inches(3.60), Inches(8.4), Inches(1.3), slide.sub_block,
                size=14.5, colour=BLUE_D, spacing=1.4)
    return page, 0

@lru_cache(maxsize=64)
def equation_art(expression, size):
    """Render a Markdown display equation at print resolution."""
    import numpy as np
    from matplotlib.font_manager import FontProperties
    from matplotlib.mathtext import MathTextParser

    dpi = 360
    font = FontProperties(size=size, math_fontfamily="stix")
    raster = MathTextParser("agg").parse(f"${expression}$", dpi=dpi, prop=font)
    mask = Image.fromarray(np.asarray(raster.image))
    image = Image.new("RGBA", mask.size, (*INK, 0))
    image.putalpha(mask)
    stream = BytesIO()
    image.save(stream, format="PNG")
    return stream.getvalue(), image.width / dpi, image.height / dpi


def add_equation(page, expression, left, top, width, size=19, max_height=None):
    blob, image_w, image_h = equation_art(expression, size)
    scale = min(1.0, width / image_w)
    if max_height is not None:
        scale = min(scale, max_height / image_h)
    image_w *= scale
    image_h *= scale
    picture = page.shapes.add_picture(BytesIO(blob), Inches(left + (width - image_w) / 2),
                                      Inches(top), Inches(image_w), Inches(image_h))
    picture._element.nvPicPr.cNvPr.set("descr", expression)
    return picture, image_h


def column_text_height(text, width, size):
    font = intro_body_font(size)
    max_width = (width - 0.20) * 288
    lines = 0
    for raw_line in text.splitlines():
        line_width = 0.0
        lines += 1
        for word in raw_line.split():
            word_width = font.getlength(word + " ")
            if line_width and line_width + word_width > max_width:
                line_width = 0.0
                lines += 1
            line_width += word_width
    return 0.12 + lines * size * 1.26 / 72


@lru_cache(maxsize=4)
def intro_body_font(size):
    return ImageFont.truetype(str(ROOT.parent / "fonts" / "Roboto-Regular.ttf"), round(size * 4))


def column_panel(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.28), Inches(9.16), Inches(0.61), slide.head,
            size=24, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.94), Inches(9.16), Inches(0.36), slide.sub,
                size=13, colour=GREY)
    rule_top = 1.40 if slide.sub or slide.meta.get("lead") else 1.05
    rule(page, Inches(0.52), Inches(rule_top), Inches(0.62), BLUE, Inches(0.035))
    if lead := slide.meta.get("lead"):
        textbox(page, Inches(0.42), Inches(1.52), Inches(9.16), Inches(0.44), lead,
                size=19, colour=BLUE_D, font=HEAD, bold=True)
    return page


def kind_columns(deck, slide):
    page = column_panel(deck, slide)
    outcome = slide.meta.get("outcome", "").strip()
    flow = slide.meta.get("flow", "").split(" | ") if slide.meta.get("flow") else []
    takeaway = slide.meta.get("takeaway", "")
    panel_top = 2.10 if slide.meta.get("lead") else 1.65
    panel_end = 4.43 if outcome or flow or takeaway else 5.02
    n_cols = max(len(slide.columns), 1)
    panel_width = 9.0 / n_cols
    head_size = 13.5 if n_cols >= 5 else 15.5
    body_size = 11.0 if n_cols >= 5 else 13
    click_groups = []

    for index, col in enumerate(slide.columns):
        left = 0.52 + index * panel_width
        width = panel_width - 0.14
        accent = PALETTE.get(col.colour, BLUE)
        panel = rule(page, Inches(left), Inches(panel_top), Inches(width),
                     INTRO_PANEL, Inches(panel_end - panel_top))
        accent_rule = rule(page, Inches(left), Inches(panel_top), Inches(width),
                           accent, Inches(0.038))
        heading = textbox(page, Inches(left + 0.10), Inches(panel_top + 0.17),
                          Inches(width - 0.20), Inches(0.37), col.head,
                          size=head_size, colour=accent, font=HEAD, bold=True)
        group = [panel.shape_id, accent_rule.shape_id, heading.shape_id]

        top = panel_top + 0.69
        for block in col.body.split("\n\n"):
            if block.startswith("$$") and block.endswith("$$"):
                pic, height = add_equation(page, block[2:-2].strip(), left + 0.17,
                                           top + 0.025, width - 0.34,
                                           size=22 if len(slide.columns) == 2 else 19)
                group.append(pic.shape_id)
                top += max(height + 0.16, 0.30)
            else:
                height = column_text_height(block, width - 0.20, body_size)
                text = textbox(page, Inches(left + 0.10), Inches(top), Inches(width - 0.20),
                               Inches(height), block, size=body_size, colour=INK, spacing=1.13)
                group.append(text.shape_id)
                top += height + 0.025
        if top > panel_end + 0.015:
            raise ValueError(f"{slide.path.name}: {col.head!r} exceeds its column by {top - panel_end:.2f} in")
        if index:
            click_groups.append(group)

    if flow:
        group = []
        slot = 8.86 / len(flow)
        for index, label in enumerate(flow):
            left = 0.52 + index * slot
            box = textbox(page, Inches(left), Inches(4.62), Inches(slot - 0.22),
                          Inches(0.47), label, size=12, colour=BLUE_D, bold=True,
                          align=PP_ALIGN.CENTER)
            box.fill.solid()
            box.fill.fore_color.rgb = PALETTE["blue_p"]
            group.append(box.shape_id)
            if index < len(flow) - 1:
                arrow = textbox(page, Inches(left + slot - 0.24), Inches(4.65),
                                Inches(0.36), Inches(0.40), "→", size=13, colour=BLUE)
                group.append(arrow.shape_id)
        click_groups.append(group)

    if takeaway or outcome:
        footer = rule(page, Inches(0.52), Inches(4.61), Inches(8.86),
                      PALETTE["blue_p"], Inches(0.5))
        message = takeaway or outcome
        if message.startswith("$$") and message.endswith("$$"):
            callout, _ = add_equation(page, message[2:-2].strip(), 0.72, 4.67, 8.46, size=19)
        else:
            callout = textbox(page, Inches(0.67), Inches(4.66), Inches(8.56), Inches(0.39),
                              message, size=15, colour=BLUE_D, font=HEAD, bold=True)
        click_groups.append([footer.shape_id, callout.shape_id])

    add_onclick_appear_animations(page, click_groups)
    return page, len(click_groups)


def kind_story(deck, slide):
    """Reveal each premise in reading order, with equations beside their context."""
    page = column_panel(deck, slide)
    takeaway = slide.meta.get("takeaway", "")
    start = 1.64 if slide.sub else 1.28
    if slide.meta.get("lead"):
        start = 2.10
    row_height = ((4.56 if takeaway else 5.04) - start) / len(slide.columns)
    click_groups = []
    for index, step in enumerate(slide.columns):
        top = start + index * row_height
        colour = PALETTE[step.colour]
        blocks = step.body.split("\n\n")
        equations = [block[2:-2].strip() for block in blocks if block.startswith("$$")]
        prose = "\n".join(block for block in blocks if not block.startswith("$$"))
        row = rule(page, Inches(0.52), Inches(top), Inches(8.86),
                   INTRO_PANEL, Inches(row_height - 0.075))
        accent = rule(page, Inches(0.52), Inches(top), Inches(0.036),
                      colour, Inches(row_height - 0.075))
        head = textbox(page, Inches(0.67), Inches(top + 0.06), Inches(8.4), Inches(0.34),
                       step.head, size=15, colour=colour, font=HEAD, bold=True)
        group = [row.shape_id, accent.shape_id, head.shape_id]
        if prose:
            width = 4.65 if equations else 8.53
            text = textbox(page, Inches(0.67), Inches(top + 0.35), Inches(width),
                           Inches(row_height - 0.41), prose, size=13, colour=INK)
            group.append(text.shape_id)
        if equations:
            slot = (row_height - 0.12) / len(equations)
            for eq_index, expression in enumerate(equations):
                size = 17 if len(equations) > 1 else 21
                _, iw, ih = equation_art(expression, size)
                max_height = slot - 0.035
                height = min(ih, ih * 3.78 / iw, max_height)
                eq_top = top + 0.025 + eq_index * slot + (slot - height) / 2
                picture, _ = add_equation(page, expression, 5.44, eq_top, 3.78, size,
                                           max_height=max_height)
                group.append(picture.shape_id)
        if index:
            click_groups.append(group)
    if takeaway:
        bar = rule(page, Inches(0.52), Inches(4.62), Inches(8.86),
                   PALETTE["blue_p"], Inches(0.48))
        question = textbox(page, Inches(0.67), Inches(4.66), Inches(8.55), Inches(0.38),
                           takeaway, size=15, colour=BLUE_D, font=HEAD, bold=True)
        click_groups.append([bar.shape_id, question.shape_id])
    add_onclick_appear_animations(page, click_groups)
    return page, len(click_groups)


def diagram_arrow(page, x1, y1, x2, y2):
    line = page.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                     Inches(x2), Inches(y2))
    line.line.color.rgb = PALETTE["blue_l"]
    line.line.width = Pt(1.8)
    line.line._get_or_add_ln().append(parse_xml(
        '<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle"/>'
    ))
    return line.shape_id


def kind_architecture(deck, slide):
    page = column_panel(deck, slide)
    lane_column = {"first": 0, "middle": 1}[slide.meta["lanes"]]
    centres = (2.27, 3.04, 3.81)
    lefts = (0.52, 3.62, 6.72)
    width = 2.66
    clicks = []

    for index, col in enumerate(slide.columns):
        x = lefts[index]
        colour = PALETTE[col.colour]
        title = textbox(page, Inches(x), Inches(1.59), Inches(width), Inches(0.37),
                        col.head, size=14.5, colour=colour, font=HEAD, bold=True,
                        align=PP_ALIGN.CENTER)
        title.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        shapes = [title.shape_id]
        if index:
            for cy in centres if lane_column in (index - 1, index) else (centres[1],):
                port = centres[1] + (cy - centres[1]) * 0.26
                y1 = cy if lane_column == index - 1 else port
                y2 = cy if lane_column == index else port
                shapes.append(diagram_arrow(page, lefts[index-1] + width + 0.02,
                                             y1, x - 0.025, y2))

        blocks = col.body.split("\n\n")
        if index == lane_column:
            for cy, label in zip(centres, blocks[:3], strict=True):
                lane = textbox(page, Inches(x), Inches(cy - 0.30), Inches(width),
                               Inches(0.60), label, size=12, colour=BLUE_D,
                               align=PP_ALIGN.CENTER, spacing=1.04)
                lane.fill.solid()
                lane.fill.fore_color.rgb = INTRO_PANEL
                lane.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
                shapes.append(lane.shape_id)
            blocks = blocks[3:]
            content_centre = 4.35
        else:
            card = rule(page, Inches(x), Inches(2.35), Inches(width),
                        PALETTE["blue_p"] if index == 2 else INTRO_PANEL, Inches(1.38))
            shapes.append(card.shape_id)
            content_centre = centres[1]
        heights = []
        for block in blocks:
            if block.startswith("$$"):
                _, iw, ih = equation_art(block[2:-2].strip(), 20)
                heights.append(min(ih, ih * (width - 0.20) / iw, 0.42))
            else:
                heights.append(column_text_height(block, width, 13))
        gap = 0.09
        top = content_centre - (sum(heights) + max(0, len(heights) - 1) * gap) / 2
        for block, height in zip(blocks, heights, strict=True):
            if block.startswith("$$"):
                pic, height = add_equation(page, block[2:-2].strip(), x + 0.10, top,
                                           width - 0.20, size=20, max_height=0.42)
                shapes.append(pic.shape_id)
            else:
                label = textbox(page, Inches(x), Inches(top), Inches(width), Inches(height),
                                block, size=13, colour=INK, align=PP_ALIGN.CENTER)
                label.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
                shapes.append(label.shape_id)
            top += height + gap
        if index:
            clicks.append(shapes)

    if takeaway := slide.meta.get("takeaway"):
        bar = rule(page, Inches(0.52), Inches(4.59), Inches(8.86),
                   PALETTE["blue_p"], Inches(0.50))
        message = textbox(page, Inches(0.67), Inches(4.64), Inches(8.55), Inches(0.38),
                          takeaway, size=15, colour=BLUE_D, font=HEAD, bold=True)
        clicks.append([bar.shape_id, message.shape_id])
    add_onclick_appear_animations(page, clicks)
    return page, len(clicks)


def kind_comparison(deck, slide):
    page = column_panel(deck, slide)
    columns = [[col.head, *col.body.split("\n\n")] for col in slide.columns]
    rows = list(zip(*columns, strict=True))
    shape = page.shapes.add_table(len(rows), len(columns), Inches(0.52), Inches(1.65),
                                  Inches(8.86), Inches(3.30))
    table = shape.table
    table.first_row = False
    table.horz_banding = False
    table.columns[0].width = Inches(3.06)
    table.columns[1].width = table.columns[2].width = Inches(2.90)
    for row_index, values in enumerate(rows):
        table.rows[row_index].height = Inches(0.66)
        fill = INTRO_PANEL if row_index % 2 else PAPER
        if row_index == 0:
            fill = PALETTE["blue_p"]
        for column_index, value in enumerate(values):
            cell = table.cell(row_index, column_index)
            cell.fill.solid()
            cell.fill.fore_color.rgb = fill
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.18)
            run = cell.text_frame.paragraphs[0].add_run()
            run.text = value
            run.font.name = HEAD if row_index == 0 else BODY
            run.font.size = Pt(15 if row_index == 0 else 13)
            run.font.bold = row_index == 0 or column_index == 0
            run.font.color.rgb = (PALETTE[slide.columns[column_index].colour]
                                  if row_index == 0 else INK)
    add_onclick_appear_animations(page, [[shape.shape_id]])
    return page, 1


def kind_build(deck, slide):
    """Progressive multi-layer click-by-click visual slide!"""
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.22), Inches(9.16), Inches(0.45), slide.head,
            size=19.5, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.66), Inches(9.16), Inches(0.30), slide.sub,
                size=11.5, colour=BLUE)
    rule(page, Inches(0.42), Inches(0.98), Inches(9.16), PALETTE["blue_p"], Inches(0.015))

    step_names = [s.strip() for s in slide.meta.get("steps", "").split(",") if s.strip()]
    click_groups = []
    for i, name in enumerate(step_names):
        img_path = FIGS / f"{name}.png"
        if not img_path.exists():
            gif_path = ANIM / f"{name}.gif"
            if gif_path.exists():
                img_path = gif_path
            else:
                raise SystemExit(f"Missing build layer: {img_path}")
        pic = page.shapes.add_picture(str(img_path), *fit(img_path, BOX_FIG, anchor="centre"))
        if i > 0:
            click_groups.append([pic.shape_id])

    if slide.caption:
        textbox(page, Inches(0.42), Inches(5.16), Inches(7.7), Inches(0.32), slide.caption,
                size=9, colour=GREY_L)
    textbox(page, Inches(8.15), Inches(5.16), Inches(0.85), Inches(0.32),
            f"▶ {len(step_names)} steps", size=8.5, colour=BLUE, align=PP_ALIGN.RIGHT)

    add_onclick_appear_animations(page, click_groups)
    return page, len(click_groups)

def kind_figure(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.22), Inches(9.16), Inches(0.45), slide.head,
            size=19, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.66), Inches(9.16), Inches(0.30), slide.sub,
                size=11.5, colour=BLUE)
    rule(page, Inches(0.42), Inches(0.98), Inches(9.16), PALETTE["blue_p"], Inches(0.015))

    img_path = FIGS / f"{slide.figure}.png"
    if not img_path.exists():
        raise SystemExit(f"Missing figure: {img_path}")
    page.shapes.add_picture(str(img_path), *fit(img_path, BOX_FIG, anchor="centre"))
    if slide.caption:
        textbox(page, Inches(0.42), Inches(5.16), Inches(8.4), Inches(0.32), slide.caption,
                size=9, colour=GREY_L)
    return page, 0

def kind_movie(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.20), Inches(9.16), Inches(0.44), slide.head,
            size=19, colour=INK, font=HEAD, bold=True)
    formula = slide.meta.get("formula", "")
    if formula:
        textbox(page, Inches(0.42), Inches(0.62), Inches(9.16), Inches(0.28), formula,
                size=10.5, colour=BLUE_D, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.90 if formula else 0.66), Inches(9.16), Inches(0.28),
                slide.sub, size=10.5, colour=GREY)

    top_y = Inches(1.22) if formula else Inches(1.02)
    box_h = Inches(3.88) if formula else Inches(4.08)

    mp4_path = ANIM / f"{slide.movie}.mp4"
    poster_path = ANIM / f"{slide.movie}.png"
    if not mp4_path.exists() or not poster_path.exists():
        raise SystemExit(f"Missing animation: {mp4_path}")

    left, top, w, h = fit(poster_path, (Inches(0.42), top_y, Inches(9.16), box_h), anchor="centre")
    movie_shape = page.shapes.add_movie(
        str(mp4_path), left, top, w, h,
        poster_frame_image=str(poster_path), mime_type="video/mp4"
    )
    set_movie_autoplay_loop(page, movie_shape.shape_id)

    if slide.caption:
        textbox(page, Inches(0.42), Inches(5.16), Inches(7.4), Inches(0.32), slide.caption,
                size=9, colour=GREY_L)
    textbox(page, Inches(7.85), Inches(5.16), Inches(1.15), Inches(0.32),
            "⟳ auto-loop MP4", size=8.5, colour=PALETTE["teal"], align=PP_ALIGN.RIGHT)
    return page, 0


def kind_video_build(deck, slide):
    """Cinematic hybrid: perpetual auto-looping MP4 on the left + progressive click-by-click
    discovery PNG layers on the right!"""
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.20), Inches(9.16), Inches(0.44), slide.head,
            size=19.0, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.64), Inches(9.16), Inches(0.30), slide.sub,
                size=11.0, colour=BLUE)
    rule(page, Inches(0.42), Inches(0.96), Inches(9.16), PALETTE["blue_p"], Inches(0.015))

    mp4_path = ANIM / f"{slide.movie}.mp4"
    poster_path = ANIM / f"{slide.movie}.png"
    if not mp4_path.exists() or not poster_path.exists():
        raise SystemExit(f"Missing animation: {mp4_path}")

    left, top, w, h = fit(poster_path, BOX_VID_LEFT, anchor="centre")
    movie_shape = page.shapes.add_movie(
        str(mp4_path), left, top, w, h,
        poster_frame_image=str(poster_path), mime_type="video/mp4"
    )

    step_names = [s.strip() for s in slide.meta.get("steps", "").split(",") if s.strip()]
    click_groups = []
    for i, name in enumerate(step_names):
        img_path = FIGS / f"{name}.png"
        if not img_path.exists():
            raise SystemExit(f"Missing video_build layer: {img_path}")
        pic = page.shapes.add_picture(str(img_path), *fit(img_path, BOX_STEP_RIGHT, anchor="centre"))
        if i > 0:
            click_groups.append([pic.shape_id])

    left_note = slide.meta.get("left_note", "").strip()
    if left_note:
        note_bg = page.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.36), Inches(4.42),
                                        Inches(5.64), Inches(0.58))
        note_bg.fill.solid()
        note_bg.fill.fore_color.rgb = RGBColor(0xF5, 0xFA, 0xF9)
        note_bg.line.color.rgb = PALETTE["teal"]
        note_bg.line.width = Pt(1.0)
        textbox(page, Inches(0.48), Inches(4.48), Inches(5.40), Inches(0.46), left_note,
                size=10.0, colour=INK, spacing=1.12)

    add_video_and_onclick_animations(page, movie_shape.shape_id, click_groups)

    if slide.caption:
        textbox(page, Inches(0.42), Inches(5.16), Inches(6.90), Inches(0.32), slide.caption,
                size=9, colour=GREY_L)
    textbox(page, Inches(7.35), Inches(5.16), Inches(1.65), Inches(0.32),
            f"MP4 loop · {len(step_names)} steps", size=8.5, colour=PALETTE["teal"], align=PP_ALIGN.RIGHT)
    return page, len(click_groups)


def kind_todo(deck, slide):
    """Minimalist editorial TODO placeholder slide (title + owner only)."""
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    # Left amber accent bar
    bar = page.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(1.55), Inches(0.10), Inches(2.45))
    bar.fill.solid()
    bar.fill.fore_color.rgb = PALETTE["amber"]
    bar.line.fill.background()

    # Compact amber TODO pill
    badge = page.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(1.58), Inches(1.05), Inches(0.34))
    badge.fill.solid()
    badge.fill.fore_color.rgb = PALETTE["amber"]
    badge.line.fill.background()
    tf = badge.text_frame
    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    r0 = p0.add_run()
    r0.text = "TODO"
    r0.font.size = Pt(11)
    r0.font.name = HEAD
    r0.font.bold = True
    r0.font.color.rgb = PAPER

    part = slide.meta.get("part", "")
    if part:
        textbox(page, Inches(1.94), Inches(1.60), Inches(7.5), Inches(0.32),
                part.upper(), size=11, colour=BLUE_D, font=HEAD, bold=True)

    textbox(page, Inches(0.75), Inches(2.08), Inches(8.8), Inches(0.70), slide.head,
            size=26, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.75), Inches(2.82), Inches(8.8), Inches(0.42), slide.sub,
                size=14, colour=GREY)

    owner = slide.meta.get("owner", "")
    if owner:
        textbox(page, Inches(0.75), Inches(3.52), Inches(8.8), Inches(0.40),
                owner, size=14.5, colour=BLUE, font=HEAD, bold=True)
    return page, 0

KINDS = {
    "todo": kind_todo,
    "title": kind_title,
    "section": kind_section,
    "statement": kind_statement,
    "columns": kind_columns,
    "comparison": kind_comparison,
    "story": kind_story,
    "architecture": kind_architecture,
    "build": kind_build,
    "video_build": kind_video_build,
    "figure": kind_figure,
    "movie": kind_movie,
}

def build() -> Path:
    deck = Presentation()
    deck.slide_width = Inches(10.0)
    deck.slide_height = Inches(5.625)

    everything = load()
    page_num, annex_num, total_clicks = 0, 0, 0

    for slide in everything:
        if slide.kind not in KINDS:
            raise SystemExit(f"{slide.path.name}: unknown kind `{slide.kind}`")
        page, clicks = KINDS[slide.kind](deck, slide)
        total_clicks += clicks
        if slide.notes:
            page.notes_slide.notes_text_frame.text = slide.notes
        if slide.annexe:
            annex_num += 1
            label = f"A{annex_num}"
        else:
            page_num += 1
            label = str(page_num)
        if slide.kind not in ("title", "section", "statement"):
            textbox(page, Inches(9.05), Inches(5.16), Inches(0.55), Inches(0.32), label,
                    size=9, colour=GREY_L, align=PP_ALIGN.RIGHT)

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    deck.save(str(TARGET))
    words = sum(len(s.notes.split()) for s in everything if not s.annexe)
    movie_count = sum(
        2 if (s.kind == "section" and s.meta.get("movie_left") and s.meta.get("movie_right"))
        else (1 if (s.kind in ("movie", "video_build") or (s.kind == "section" and s.movie)) else 0)
        for s in everything
    )
    print(f"SUCCESS: {page_num} main slides + {annex_num} proof annexes ({total_clicks} on-click animations + {movie_count} looping MP4s)")
    print(f"Output : {TARGET}")
    print(f"Speaker notes: {words} words (~{words / 140:.1f} min read aloud)")
    return TARGET

if __name__ == "__main__":
    build()
