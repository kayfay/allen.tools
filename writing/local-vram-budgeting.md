---
layout: article
title: Running Models Around a 4 GB GTX 1650 (and When I Move to Colab)
short_title: Local VRAM Budgeting
eyebrow: Architecture Note 03 / Local AI Limits
subtitle: What broke on Ollama and llama.cpp locally, how I fit embeddings and reranking into ~670 MB on a 4 GB card, and when I offload heavy runs to Google Colab.
description: Practical notes on sharing 4 GB local VRAM across bge-small and bge-reranker-v2-m3 with FTS5 fallback and Google Colab overflow.
topic: Local AI Infra
read_time: 3 min
date_iso: 2026-12-23
date_label: Dec 2026
authorship: human-drafted
---

> **TL;DR:** I don't pretend everything fits on a laptop GPU. I keep local retrieval around ~670 MB on my 4 GB GTX 1650, fall back to SQLite `FTS5` when memory gets tight, and push bigger jobs to Google Colab.

## What Kept Dying on My Local Box
I tested Ollama for a while to run models locally, then moved to `llama.cpp`. Larger models still couldn't load cleanly into memory, and I kept having to kill stuck runs just to get my machine back.

Fortunately I pay for Google Workspace, so I leaned on Google Colab notebooks with 16 GB VRAM and extended RAM whenever a job outgrew my local 4 GB card.

## How I Keep the Local Part Small
- My local budget is 4,096 MB VRAM and 11 GiB system RAM, and I keep sensitive operational data local.
- With dynamic idle eviction (`llama-swap`), `bge-small-en-v1.5` and `bge-reranker-v2-m3` share about ~670 MB of VRAM (around 16.4% of the card).
- When another process grabs GPU memory, retrieval falls back to SQLite `FTS5` keyword ranking instead of crashing the alert daemon.

## Same Habit at Larger Scale
Lazy loading, idle eviction, clear memory caps, and a plain fallback path matter just as much on cloud inference bills as they do on a 4 GB card.
