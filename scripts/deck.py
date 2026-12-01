"""Assemble the Muffliato PPTX with native OOXML on-click progressive animations
and perpetual looping embedded MP4 videos.

Follows culling-presentation doctrine:
  - 100% English, zero text walls, visual-first editorial light palette
  - Click-by-click progressive reveals (<p:timing> Entrance animations)
  - Embedded looping MP4 videos (repeatCount="indefinite")
  - Separate numbering: 1..14 for main talk (7 slides for Act III Muffliato), A1..A5 for compact proof annexes
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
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

def kind_columns(deck, slide):
    page = deck.slides.add_slide(deck.slide_layouts[6])
    set_bg(page)
    textbox(page, Inches(0.42), Inches(0.24), Inches(9.16), Inches(0.48), slide.head,
            size=20, colour=INK, font=HEAD, bold=True)
    if slide.sub:
        textbox(page, Inches(0.42), Inches(0.70), Inches(9.16), Inches(0.32), slide.sub,
                size=11.5, colour=BLUE)
    rule(page, Inches(0.42), Inches(1.02), Inches(9.16), PALETTE["blue_p"], Inches(0.015))

    n = max(len(slide.columns), 1)
    width = Inches(9.16 / n - 0.22)
    outcome = slide.meta.get("outcome", "").strip()
    body_h = Inches(2.55 if outcome else 3.2)

    click_groups = []
    for k, col in enumerate(slide.columns):
        left = Inches(0.42 + k * (9.16 / n))
        h_box = textbox(page, left, Inches(1.32), width, Inches(0.42), col.head, size=14.5,
                        colour=PALETTE.get(col.colour, BLUE), font=HEAD, bold=True)
        b_box = textbox(page, left, Inches(1.80), width, body_h, col.body, size=11.5,
                        colour=GREY, spacing=1.42)
        if k > 0:  # Column 1 visible immediately; Columns 2, 3 reveal on click!
            click_groups.append([h_box.shape_id, b_box.shape_id])

    if outcome:
        arrow = page.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(0.42), Inches(4.55),
                                      Inches(2.90), Inches(0.56))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = PALETTE["blue_p"]
        arrow.line.color.rgb = BLUE
        arrow.line.width = Pt(1.25)
        arrow.text_frame.text = ""
        out_box = textbox(page, Inches(3.55), Inches(4.53), Inches(5.8), Inches(0.62), outcome,
                          size=24, colour=BLUE_D, font=HEAD, bold=True)
        click_groups.append([arrow.shape_id, out_box.shape_id])

    add_onclick_appear_animations(page, click_groups)
    return page, len(click_groups)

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
