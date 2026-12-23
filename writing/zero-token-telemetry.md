---
layout: article
title: Zero-Token Telemetry & 7-Day Cooldown Firewalls
short_title: Zero-Token Telemetry
eyebrow: Architecture Note 02 / Calm Autonomous Daemons
subtitle: How pure Python/SQL polling plus rolling SQLite semantic cooldown windows eliminate runaway token bills and operator alarm fatigue.
description: Essay on designing zero-token nominal telemetry daemons and 7-day SQLite cooldown firewalls for multi-agent systems.
topic: Agent Harnesses
read_time: 4 min
date_iso: 2026-12-23
date_label: Dec 2026
---

> **TL;DR:** An autonomous monitoring agent that calls an LLM every 15 minutes to say *"all nominal"* wastes 96 API calls/day per watcher. Let deterministic Python/SQL watch in silence; wake the LLM only on novel breaches.

## Three Laws of Calm Agent Alerting
1. **Nominal Silence (0 Tokens):** Every 15-minute poll runs strictly in Python/SQL. Healthy ticks log to SQLite and sleep immediately.
2. **Rolling 7-Day Cooldown Firewall:** Equivalent-severity anomalies hash into a rolling 168-hour SQLite suppression window so repeat alerts never spam supervisors.
3. **Distinct Human-Factors Voice:** Rare legitimate breaches wake the synthesis layer (*Dr. Cox* persona in OpenJarvis) to cut through notification blindness while carrying strictly pre-computed deterministic facts.

## Escalation Bypass Rule
Cooldown suppression never hides *worsening* incidents: if severity climbs from `warning` to `critical`, the composite key changes and escalates immediately through exponential backoff + jitter failover routing.
