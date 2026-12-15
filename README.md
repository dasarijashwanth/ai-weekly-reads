# AI Weekly Reads

Turn AI videos and podcasts into a weekly reading edition: Markdown, EPUB-ready HTML, and a Substack-ready draft.

Built by Jashwanth Dasari. Original implementation.

## What it does
1. Discovery: read config/sources.json and inbox/links.txt
2. Transcript: fetch captions / RSS text, cache locally.
3. Summarize: pluggable interface, offline extractive fallback.
4. Digest: output/latest.md, output/substack.md, EPUB if pandoc.

## Quick start
pip install -r requirements.txt
python -m scripts.build_digest --sample
python -m pytest tests -q

## Layout
scripts/models.py, discovery.py, transcript.py, summarize.py, digest.py, build_digest.py, tests/

## Roadmap
Live discovery, RSS polling, LLM summaries, Kindle delivery, weekly schedule.
