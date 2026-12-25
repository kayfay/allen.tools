---
layout: article
title: Zero-Token Telemetry, Dr. Cox, and the 7-Day Cooldown Firewall
short_title: Zero-Token Telemetry
eyebrow: Architecture Note 02 / Calm Agent Alerts
subtitle: Why I built a 7-day SQLite cooldown, named my agents after Scrubs characters, and kept nominal polling off LLMs altogether.
description: Practical design notes on zero-token polling, 7-day cooldown suppression, and avoiding canned agent alerts.
topic: Agent Harnesses
read_time: 3 min
date_iso: 2026-12-23
date_label: Dec 2026
authorship: human-drafted
---

> **TL;DR:** Polling an LLM every 15 minutes just to say "everything's fine" wastes 96 API calls a day. Python and SQL watch quietly at 0 tokens, and the agent only speaks up when something is actually new or getting worse.

## Why I Built the Dr. Cox Voice and the 7-Day Cooldown
My first version of the alert voice was a stale 12 or 13 line JSON file. Between formatting bugs and message limits, every alert came out sounding canned and repetitive.

I named the reviewer agent after Dr. Perry Cox from *Scrubs* because I like the show a lot and it's the quickest way I've found to pack 10 seasons of real personality into an agent. I already had agents named JD and Turk from the show, so I kept the naming going.

Personality didn't fix alert spam by itself, so I added a 7-day rolling SQLite cooldown firewall. It stops Dr. Cox from reusing the same phrases or nagging about duplicate issues. If a sandwich plate slips into the red with meat cost over 39%, I want to see it once, not get reminded 5 times a day.

## When It Still Interrupts Me
The cooldown doesn't hide things that get worse. If severity jumps from `warning` to `critical`, the composite key changes and the alert breaks straight through with exponential backoff and jitter failover.
