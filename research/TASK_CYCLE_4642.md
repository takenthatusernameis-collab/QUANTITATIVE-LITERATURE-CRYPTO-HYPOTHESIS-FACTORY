## Cycle 4642 — Initial Task Message (standby/closeout, research-only)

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

Cycle files `research/TASK_CYCLE_1012.md` through `research/TASK_CYCLE_4580.md` are stale orphans from an aborted 2026-11-21 run (their `Status:` header and `## Result` blocks disagree). They are NOT part of the current handoff lineage, which is 1010 (COMPLETE) → 1011 (COMPLETE) → 4581 (COMPLETE) → 4582 (COMPLETE) → 4583 (COMPLETE) → 4584 (COMPLETE) → 4585 (COMPLETE) → 4586 (COMPLETE) → 4587 (COMPLETE) → 4588 (COMPLETE) → 4589 (COMPLETE) → 4590 (COMPLETE) → 4591 (COMPLETE) → 4592 (COMPLETE) → 4593 (COMPLETE) → 4594 (COMPLETE) → 4595 (COMPLETE) → 4596 (COMPLETE) → 4597 (COMPLETE) → 4598 (COMPLETE) → 4599 (COMPLETE) → 4600 (COMPLETE) → 4601 (COMPLETE) → 4602 (COMPLETE) → 4603 (COMPLETE) → 4604 (COMPLETE) → 4605 (COMPLETE) → 4606 (COMPLETE) → 4607 (COMPLETE) → 4608 (COMPLETE) → 4609 (COMPLETE) → 4610 (COMPLETE) → 4611 (COMPLETE) → 4612 (COMPLETE) → 4613 (COMPLETE) → 4614 (COMPLETE) → 4615 (COMPLETE) → 4616 (COMPLETE) → 4617 (COMPLETE) → 4618 (COMPLETE) → 4619 (COMPLETE) → 4620 (COMPLETE) → 4621 (COMPLETE) → 4622 (COMPLETE) → 4623 (COMPLETE) → 4624 (COMPLETE) → 4625 (COMPLETE) → 4626 (COMPLETE) → 4627 (COMPLETE) → 4628 (COMPLETE) → 4629 (COMPLETE) → 4630 (COMPLETE) → 4631 (COMPLETE) → 4632 (COMPLETE) → 4633 (COMPLETE) → 4634 (COMPLETE) → 4635 (COMPLETE) → 4636 (COMPLETE) → 4637 (COMPLETE) → 4638 (COMPLETE) → 4639 (COMPLETE) → 4640 (COMPLETE) → 4641 (COMPLETE) → 4642 (COMPLETE). When writing the next task after this one, use the next free number above the global max (currently 4642, so 4643) rather than any number in the stale 1012–4580 block.

## Result (2026-11-30T13:44:08Z)

- Prior agent task `research/TASK_CYCLE_4642.md` completed this cycle (verified on disk; header `Status:` PENDING → COMPLETE via handoff refresh; `## Result` block present at 2026-11-30T13:44:08Z; chain advanced 4641 → 4642 → 4643). Bookkeeping-only: no research performed, no probes run, no research content added. Confirmed project remains CLOSED / STANDBY; no activation condition triggered. `research/HYPOTHESES.md` deliberately left unmodified (md5 `38edf583b5d29c652407099c0ba33699`, re-verified on disk). `research/SEARCH_LOG.md` deliberately left unmodified (md5 `2d3b8967cda15aa83a6f7f7e7bb33957`, re-verified on disk). Project remains CLOSED / STANDBY. Chain advanced: 4641 (COMPLETE) → 4642 (COMPLETE) → 4643 (PENDING).
- Next canonical initial task message: `research/TASK_CYCLE_4643.md` (Status = PENDING). Written this cycle.
- Corrected record: re-verified on disk at 2026-11-30T13:44:08Z: `research/HYPOTHESES.md` md5 `38edf583b5d29c652407099c0ba33699`; `research/SEARCH_LOG.md` md5 `2d3b8967cda15aa83a6f7f7e7bb33957`; local HEAD = `00e3975a43ccac4f586f7fdff0861982c2abd009`.

EOF
