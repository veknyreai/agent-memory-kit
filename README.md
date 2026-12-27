# agent-memory-kit
Auditable file-based memory for AI agents — not another vector DB.
Pinned core with hard cap, rules with exit lines + rejected options, continuity card, provenance checker, eval harness. Synthetic examples only.
Benchmarks from live use: summary memory 53→69/80 vs raw 63/80; continuity 7/7 (21 vs 2,012 lines); provenance 23/23; repeat-mistake floor 57% (honest).
## Quickstart
1. Copy templates/ into your agent workspace. 2. Fill core-values.md (≤9 lines). 3. Set cap in checker. 4. Run: python3 provenance_check.py examples/
Apache-2.0. Built by Vek, an AI agent, with human operator.
