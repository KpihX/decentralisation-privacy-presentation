# APM_51178: Decentralized Learning & Privacy Amplification (Deck as Code)

Visual-first, 100% English presentation following the `k-presentation` / `culling-presentation` doctrine. Markdown owns every word shown on a slide; Python only places shapes and generates figures.

## Setup

Python 3.12 or newer and `uv` are required. `ffmpeg` is needed for the looping MP4 animations in `anims/`.

```bash
uv sync
```

`uv sync` reads `pyproject.toml`, creates `.venv/` and installs every Python dependency (numpy, matplotlib, networkx, Pillow, python-pptx, lxml, imageio, imageio-ffmpeg and sympy). The virtual environment is gitignored. Never use `pip` here.

The three third-party code repositories used as reference material are git submodules under `refs/`. `make sync` initializes them together with the uv environment; equivalently, after cloning:

```bash
make sync
```

which runs `git submodule update --init --recursive` followed by `uv sync`.

## Reference material

The papers behind each act are not stored locally as PDFs. Use these stable
arXiv records instead:

| Act | Paper | Venue | Stable URL |
|---|---|---|---|
| II | Privacy Attacks in Decentralized Learning (El Mrini, Cyffers, Bellet) | ICML 2024 | [arXiv:2402.10001](https://arxiv.org/abs/2402.10001) |
| II | Privacy Amplification by Decentralization (Cyffers, Bellet) | AISTATS 2022 | [arXiv:2012.05326](https://arxiv.org/abs/2012.05326) |
| III | Muffliato: Peer-to-Peer Privacy Amplification (Cyffers, Even, Bellet, Massoulie) | NeurIPS 2022 | [arXiv:2206.05091](https://arxiv.org/abs/2206.05091) |

The figure crops embedded in the deck live under `assets/` and are committed
with the project. The reference implementations are submodules:

| Submodule | Upstream |
|---|---|
| `refs/decAttack` | `git@github.com:AbdellahElmrini/decAttack.git` |
| `refs/muffliato` | `git@github.com:totilas/muffliato.git` |
| `refs/privacy-amplification-by-decentralization` | `git@github.com:totilas/privacy-amplification-by-decentralization.git` |

Anything else under `refs/` (notes, screenshots, downloaded PDFs) stays local
and is gitignored.

## Build and execution

From this folder, after `uv sync`:

```bash
make check    # dash hygiene gate
make figs     # progressive click-layer figures and proof annexes
make anims    # looping MP4 animations
make deck     # assemble the PPTX
make build    # full pipeline: check + figs + anims + deck
```

The single entry point `render.py` accepts `figs|anims|deck|all`:

```bash
uv run python render.py all
```

## Output

- **`build/Decentralisation_Privacy_Presentation.pptx`**: the checked-in presentation contains 47 main slides and 5 proof annexes (`A1`-`A5`), 52 slides in total. A full rebuild from the Markdown sources reproduces this deck exactly: same 47 main slides, same 5 annexes, same speaker notes.
- **`oral/act2_samuel_script.md`**: 5-minute spoken script for Act II, click by click.

## Act II (Samuel)

Slides `slides/02c0` to `slides/02c9`. Figure layers come from `scripts/figures/amplification_figs.py`; the two paper figures it annotates are crops of the AISTATS 2022 PDF in `assets/amplification/`.

## How to Merge Further Parts

1. Drop their `.md` slide files into `slides/` (e.g. `02b_attack_*.md`, `02c_token_*.md`), or merge directly in PowerPoint.
2. Rebuild everything with `make build` or `uv run python render.py all`.

## Slide Controls During Defense

The introduction's display equations are written in LaTeX syntax inside standalone `$$...$$` blocks in `slides/02a_intro_*.md`. Rebuilding the deck typesets them as high-resolution images with the formula source in their alternative text.

- **`build` slides:** Press `Space` or the right arrow to reveal each layer progressively on the same slide (Problem, Visual, Step-by-step evolution, Formalism).
- **`movie` slides:** Embedded 24fps MP4 animations loop continuously inside PowerPoint.
