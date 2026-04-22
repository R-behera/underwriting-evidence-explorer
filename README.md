# Underwriting Evidence Explorer

A production-style derivative project inspired by [HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything).

## Real-world problem

Underwriters often review mixed evidence packs containing PDFs, scanned forms, tables, emails, and photos. They need grounded retrieval that surfaces the right evidence fast and explains why it matters to the risk decision.

## Why this project exists

This derivative turns a broad RAG framework into an underwriter-facing evidence workstation with case summaries, grounded snippets, and explicit rationale tied to insurability decisions.

## Upstream source

- Upstream repo: [HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything)
- Upstream stars: 17441
- Upstream description: "RAG-Anything: All-in-One RAG Framework"
- Upstream last updated: 2026-04-22T19:03:21Z

## What I changed in the derivative

- Framed the project around a specific operator and decision workflow.
- Added a unique UI and domain-specific language instead of a generic framework demo.
- Added deployment-ready scaffolding with API endpoints, Docker packaging, docs, and a demo surface.
- Added upstream audit and improvement documents to explain the gap between framework capability and productized usage.

## Repo structure

- `src/app/main.py`: FastAPI service and API endpoints
- `src/app/web/index.html`: unique front-end
- `docs/architecture.md`: system framing
- `docs/upstream_audit.md`: lightweight upstream audit
- `docs/improvement_plan.md`: how the derivative differs and why
- `research/upstream_snapshot.json`: metadata snapshot
- `demo/index.html`: demo surface copy
- `demo/screenshot.svg`: visual asset for sharing

## Audit snapshot

- File count scanned: 102
- Tests present: True
- Docker packaging present: False
- CI present: True
- TODO/FIXME/HACK markers found: 0

## Quick start

```bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
```
