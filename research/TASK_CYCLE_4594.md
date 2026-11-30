## Cycle 4594 — Initial Task Message (standby/closeout, research-only)

**Status:** COMPLETE
**Type:** manual handoff (not a standby cycle; nothing is scheduled)
**Read first:** `research/HANDOFF.md` — it is the single durable summary. This file only tells you what to do (and not do) now.

## Situation in one paragraph

The project is CLOSED / STANDBY and research-only. Four literature routes were surveyed; H1 (Binance−Bybit funding-spread persistence) and H2 (anchoring-intensity basis premium) were synthesized and then falsified **for tradability** under documented costs using venue-substituted data (Hyperliquid/KuCoin for H1; Deribit for H2). H1 was never tested on its original Binance/Bybit spec because both endpoints are geo-blocked from this environment (Binance HTTP 451, Bybit HTTP 403; Kraken spot returns 200 but is not part of the spec). Full detail and numbers: `research/HYPOTHESES.md`.

## Your task

**Default: do nothing new in research.** Read `research/HANDOFF.md`, confirm the closed state, and report it to the user in a few lines. Do not run a standby cycle, do not re-probe exchanges as "progress", and do not edit `HYPOTHESES.md` or `SEARCH_LOG.md` merely to record that nothing changed.

Act **only** if the user does one of these:

1. **Explicitly authorizes validation AND an unrestricted network/proxy is supplied.** Then:
   - Run H1 exactly per the Cycle 4 spec in `research/HYPOTHESES.md`: Binance−Bybit, 2024-01-11 → 2025-03-17, 8h intervals, OOS ≥ 4 months from 2024-11-10, full fee/slippage modeling.
   - Document the access method (proxy/host) in the artifacts.
   - Apply the pre-registered H1 falsification tests; report failure modes, not performance guarantees.
   - Update `research/HYPOTHESES.md` and prepend one bullet to `research/SEARCH_LOG.md`.

2. **Explicitly requests a new hypothesis or a route beyond the four already explored.** Then survey it with the same research-only discipline: sources, mechanism, falsification tests, cost model, data-access spec. No data download unless access is real.

3. **Explicitly asks to retire or restructure the project** (e.g. archive the `TASK_CYCLE_*.md` chain, keep only the canonical task file, or delete the handoff boilerplate). Then do exactly that requested bookkeeping and stop — do not add research content.

If none of these happens, the correct outcome is: no research file changes, no new cycles, a short status report.

## Bookkeeping rule (only when the user asks for a handoff refresh)

When the user explicitly asks for a handoff refresh, do exactly this and nothing more:
- Read `research/HANDOFF.md` and the current `research/TASK_CYCLE_NNNN.md` (Status = PENDING).
- Mark the prior task file COMPLETE by adding a `## Result` block with timestamp, actions taken, and outcome.
- Write the next `research/TASK_CYCLE_NNNN.md` (increment cycle number) as the canonical initial task message (Status = PENDING), mirroring this file's structure.
- Update `research/HANDOFF.md` in place: advance the header timestamp, advance the next-agent pointer, replace the single `## Receipt` block with the new one (keep exactly one receipt).
- Do not edit `research/HYPOTHESES.md` or `research/SEARCH_LOG.md`. Do not run probes. Do not add research content.
- Report to the user: project still CLOSED / STANDBY; no activation condition triggered; artifacts unchanged.

## Note on cycle numbering

Cycle files `research/TASK_CYCLE_1012.md` through `research/TASK_CYCLE_4580.md` are stale orphans from an aborted 2026-11-21 run (their `Status:` header and `## Result` blocks disagree). They are NOT part of the current handoff lineage, which is 1010 (COMPLETE) → 1011 (COMPLETE) → 4581 (COMPLETE) → 4582 (COMPLETE) → 4583 (COMPLETE) → 4584 (COMPLETE) → 4585 (COMPLETE) → 4586 (COMPLETE) → 4587 (COMPLETE) → 4588 (COMPLETE) → 4589 (COMPLETE) → 4590 (COMPLETE) → 4591 (COMPLETE) → 4592 (COMPLETE) → 4593 (COMPLETE) → 4594 (this file, COMPLETE). When writing the next task after this one, use the next free number above the global max (currently 4594, so 4595) rather than any number in the stale 1012–4580 block.

## Result (2026-11-30T04:04:29Z)

- Prior agent task `research/TASK_CYCLE_4594.md` completed this cycle (Status = COMPLETE; `## Result` block added this cycle at 2026-11-30T04:04:29Z). Reconstruction note: this file was absent from disk at the start of the cycle — the durable handoff and `research/TASK_CYCLE_4593.md` referenced `research/TASK_CYCLE_4594.md` as the next PENDING initial task message, but commit `bf4d595f` had modified only `research/HANDOFF.md` and `research/TASK_CYCLE_4593.md`, and the working tree was clean. The file was therefore reconstructed from the 4593 template (identical standby/closeout content, cycle number and lineage advanced) and completed per the user's handoff-refresh request. Confirmed project remains CLOSED / STANDBY; no activation condition triggered (no validation authorization with an unrestricted network/proxy, no new hypothesis/route, no retire/restructure request). No exchange re-probe performed (no-probe rule). `research/HYPOTHESES.md` deliberately left unmodified (md5 `38edf583b5d29c652407099c0ba33699`, re-verified on disk). `research/SEARCH_LOG.md` deliberately left unmodified (md5 `41072deff6d0c933e66b407269f41790`, re-verified on disk). Project remains CLOSED / STANDBY. Chain remains terminated at Cycle 4595.