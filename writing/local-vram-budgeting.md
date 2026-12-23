---
layout: article
title: Sharing 4 GB of Local VRAM Across Embeddings, Rerankers & ML
short_title: Local VRAM Budgeting
eyebrow: Architecture Note 03 / Constrained AI Systems
subtitle: Running dense semantic memory and reranking inside consumer GPU limits using llama-swap auto-eviction and graceful FTS5 fallback.
description: Technical guide to sharing 4 GB VRAM across bge-small embeddings and bge-reranker-v2-m3 with graceful FTS5 fallback.
topic: Local AI Infra
read_time: 4 min
date_iso: 2026-12-23
date_label: Dec 2026
---

> **TL;DR:** You don't need an 80 GB cluster for production RAG and agent routing. With dynamic idle eviction (`llama-swap`) and lexical fallback (`FTS5`), `bge-small-en-v1.5` + `bge-reranker-v2-m3` fit comfortably inside ~670 MB VRAM on a 4 GB GTX 1650.

## Architectural Constraints
- **Budget:** 4,096 MB VRAM, 11 GiB system RAM, air-gapped privacy preference.
- **Active Footprint:** ~670 MB combined for embeddings and cross-encoder reranking (only 16.4% of total VRAM).
- **Preemption Survival:** Competing local workloads can transiently claim GPU memory. Rather than crashing alerts, retrieval gracefully drops back to SQLite `FTS5` lexical ranking until the gateway reloads.

## What Transfers to Enterprise Scale
The exact same discipline&mdash;lazy loading, idle eviction, explicit memory budgets, and deterministic fallback ladders&mdash;cuts cloud inference bills dramatically at 100&times; scale.
