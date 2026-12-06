"""Single entry point to rebuild figures, looping MP4 animations, and the Muffliato PPTX.
Usage:
    uv run --with matplotlib --with networkx --with numpy --with imageio --with imageio-ffmpeg --with python-pptx --with pillow --with lxml python3 render.py [figs|anims|deck|all]
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"

def run(script: Path):
    print(f"==> Running {script.name}...")
    subprocess.run([sys.executable, str(script)], check=True)

mode = sys.argv[1] if len(sys.argv) > 1 else "all"
if mode in ("figs", "all"):
    run(SCRIPTS / "figures" / "muffliato_figs.py")
    run(SCRIPTS / "figures" / "amplification_figs.py")
if mode in ("anims", "all"):
    run(SCRIPTS / "figures" / "anims.py")
if mode in ("deck", "all"):
    run(SCRIPTS / "deck.py")
