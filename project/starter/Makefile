SHELL := /bin/bash

export PATH := $(CURDIR)/.venv/bin:$(PATH)

export PHOENIX_HOST_ROOT_PATH ?= /proxy/6006

.PHONY: run stop evals pdf

run: stop
	python -m multimodal_moderation

stop:
	-pkill -f "[m]ultimodal-moderation"
	-fuser -k 4317/tcp 6006/tcp 2>/dev/null
	@sleep 1

evals:
	python save_evals.py
	python merge_evals.py

pdf:
	python -m ensurepip --upgrade
	python -m pip install reportlab "pillow<12"
	python build_run_evidence_pdf.py