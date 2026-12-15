---
name: race-condition-bounty-hunter
description: Audit web and API targets for race conditions - limit overrun, double-claim, TOCTOU, balance/quota races, and workflow state races. Use when an endpoint checks a limit, balance, coupon, or state and then acts on it.
---

# Race Condition Bounty Hunter

A race pays when you break an invariant the program relies on:
balance never below zero, a coupon spends once, a limit holds.
Two 200s are a lead, not a finding. This skill forces the
invariant, the interleaving, and the final state into the open
before you report.

## Workflow

1. **Map invariants** with `templates/RACE-MAP.md`: every endpoint
   that checks-then-acts (balance, limit, stock, coupon, quota,
   state), what must stay true, and where the window is.
2. **Run the 5 patterns** in `patterns/` in order: limit overrun,
   double-claim, TOCTOU, balance/quota, workflow state.
3. **Hunt mitigations before claiming**: row locks, atomic
   decrement, idempotency keys, unique constraints, serialisable
   transactions, per-account rate limits. Note which survive.
4. **Prove impact** with test accounts and small values: a
   repeatable parallel harness (same request, N parallel, last-byte
   or barrier sync where supported), success count, and the final
   balance/state in numbers. Run it more than once; report the
   hit rate honestly.
5. **Report** with `templates/REPORT-TEMPLATE.md`: invariant,
   exact requests, parallelism, final state, fix.

## Rules

- In-scope assets and test accounts only; small values; clean up
  state you created where the program allows.
- Never race real users' funds, stock, or quotas. No high-volume
  flooding: the smallest parallelism that proves it wins.
- A flaky one-off is a lead. Repeatable or it does not ship.
