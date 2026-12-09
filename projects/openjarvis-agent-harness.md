---
layout: default
title: OpenJarvis Multi-Agent Telemetry & Persona Harness
description: Case study on local GPU embedding gateways, bounded retry routing, SQLite anti-repetition firewalls, and maker-checker agent isolation.
---

# OpenJarvis Multi-Agent Telemetry & Persona Harness

## Problem & Constraints
Running multiple autonomous agents on consumer hardware (4 GB VRAM, 11 GiB RAM) requires strict memory hygiene, fault isolation, and deterministic verification so agents never hallucinate metrics or starve each other of GPU resources.

## Architecture & Decisions
- **Shared Local GPU Gateway:** `llama-swap` (`127.0.0.1:8091`) serves `bge-small-en-v1.5` and `bge-reranker-v2-m3` (~670 MB VRAM combined, auto-evicting on idle) with graceful `FTS5` fallback.
- **Maker-Checker Isolation:** Domain-specific operational agents remain strictly isolated from general system watchdogs and read-only morning trace auditors.
- **Anti-Repetition Firewall:** A 7-day rolling SQLite utterance history prevents repetitive alerts and preserves operator attention.

## Results & Verification
- Zero LLM token spend during nominal telemetry intervals.
- 76/76 automated runtime and webhook router tests passing.
