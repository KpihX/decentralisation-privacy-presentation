SHELL := /bin/zsh

.PHONY: help check figs anims build push status log

help:  ## Show this help
	@grep -E '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

check:  ## Run dashes hygiene gate
	sh scripts/check-dashes.sh

figs:  ## Generate all progressive click-layer figures & proof annexes
	uv run --with matplotlib --with networkx --with numpy python3 scripts/figures/muffliato_figs.py
	uv run --with matplotlib --with networkx --with numpy --with pillow --with sympy python3 scripts/figures/decattack_figs.py
	uv run --with matplotlib --with numpy --with pillow python3 scripts/figures/amplification_figs.py

anims:  ## Generate perpetual looping MP4 animations
	uv run --with matplotlib --with networkx --with numpy --with imageio --with imageio-ffmpeg --with pillow python3 scripts/figures/anims.py

build: check  ## Assemble PPTX deck (runs check first)
	uv run --with python-pptx --with pillow --with lxml --with matplotlib python3 scripts/deck.py

push:  ## Push to GitLab first, then GitHub
	@branch="$$(git branch --show-current)"; \
	git push gitlab "$$branch" && git push github "$$branch"

status:  ## Git status
	@git status -sb

log:  ## Recent commits
	@git log --oneline -10
