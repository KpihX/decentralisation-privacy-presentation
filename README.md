# APM_51178: Decentralized Learning & Privacy Amplification (Deck as Code)

Visual-first, 100% English presentation following the `k-presentation` / `culling-presentation` doctrine.

## Output
- **`build/Decentralisation_Privacy_Presentation.pptx`**: 15 main slides (Act III intro + 7 Muffliato slides + 4 teammate/joint TODO placeholders + framing) and 5 compact proof annexes (`A1`-`A5`), native PowerPoint on-click progressive animations, and 5 embedded auto-looping MP4 videos.

## How to Merge Anh-Mai's (Act I) & Samuel's (Act II) Parts
1. Drop their `.md` slide files into `slides/` (e.g. `02a_attack_*.md`, `02b_token_*.md`), or merge directly in PowerPoint.
2. Rebuild everything in one command:
   ```bash
   uv run --with matplotlib --with networkx --with numpy --with imageio --with imageio-ffmpeg --with python-pptx --with pillow --with lxml python3 render.py all
   ```

## Slide Controls During Defense
- **`build` slides (▶ N steps):** Press `Space` or `→` to reveal each layer progressively on the same slide (Problem → Visual → Step-by-step evolution → Formalism).
- **`movie` slides (⟳ auto-loop MP4):** Embedded 24fps MP4 animations loop continuously right inside PowerPoint.
