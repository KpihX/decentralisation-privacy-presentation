SHELL := /bin/zsh

.PHONY: help sync submodules check figs anims deck build push status log

help:  ## Show this help
	@grep -E '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

sync: submodules  ## Init reference submodules, then create the locked uv environment (never pip)
	uv sync

submodules:  ## Init and update the three reference git submodules under refs/
	git submodule update --init --recursive

check:  ## Run dashes hygiene gate and slide-key validation
	sh scripts/check-dashes.sh

figs:  ## Generate all progressive click-layer figures and proof annexes
	uv run python scripts/figures/muffliato_figs.py
	uv run python scripts/figures/amplification_figs.py
	uv run python scripts/figures/decattack_figs.py

anims:  ## Generate perpetual looping MP4 animations
	uv run python scripts/figures/anims.py

deck:  ## Assemble the PPTX deck
	uv run python scripts/deck.py

build: check figs anims deck  ## Full reproducible pipeline

push:  ## Push to GitLab first, then GitHub
	@branch="$$(git branch --show-current)"; \
	git push gitlab "$$branch" && git push github "$$branch"

status:  ## Git status
	@git status -sb

log:  ## Recent commits
	@git log --oneline -10
