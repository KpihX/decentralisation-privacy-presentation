# APM_51178: Decentralized Learning & Privacy Amplification (Deck as Code)

Visual-first, 100% English presentation following the `k-presentation` / `culling-presentation` doctrine.

## Output
- **`build/Decentralisation_Privacy_Presentation.pptx`**: 29 main slides, including the 16-slide introduction and the Muffliato section, plus 5 proof annexes (`A1`-`A5`). Includes native PowerPoint on-click animations and embedded looping MP4 videos.

## How to Merge Anh-Mai's (Act I) & Samuel's (Act II) Parts
1. Drop their `.md` slide files into `slides/` (e.g. `02b_attack_*.md`, `02c_token_*.md`), or merge directly in PowerPoint.
2. Rebuild everything in one command:
   ```bash
   uv run --with matplotlib --with networkx --with numpy --with imageio --with imageio-ffmpeg --with python-pptx --with pillow --with lxml python3 render.py all
   ```

## Slide Controls During Defense

The introduction's display equations are written in LaTeX syntax inside standalone `$$...$$` blocks in `slides/02a_intro_*.md`. Rebuilding the deck typesets them as high-resolution images with the formula source in their alternative text.

- **`build` slides (▶ N steps):** Press `Space` or `→` to reveal each layer progressively on the same slide (Problem → Visual → Step-by-step evolution → Formalism).
- **`movie` slides (⟳ auto-loop MP4):** Embedded 24fps MP4 animations loop continuously right inside PowerPoint.
