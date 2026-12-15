# Race Audit Checklist (run before you report)

## Scope and safety
- [ ] Endpoint in scope; test accounts only; small values
- [ ] Smallest parallelism that proves it; no flooding
- [ ] Cleanup plan for state you create

## Invariant
- [ ] Invariant stated in one line (what must never happen)
- [ ] Sequential control: same requests one-by-one are refused
- [ ] Window identified: check and act are separate steps

## Mitigation hunt
- [ ] Row lock / atomic conditional update checked
- [ ] Idempotency key: present, and keyed on the right thing
- [ ] Unique constraint on one-time value checked
- [ ] Per-account (not per-session/route) enforcement checked
- [ ] Rate limit: does it actually serialise, or just slow you

## Proof
- [ ] Parallel harness repeatable; hit rate over 3+ runs recorded
- [ ] Final state in numbers (balance, total granted, end state)
- [ ] Requests + responses captured; timestamps show overlap
- [ ] Impact honest: money, quota, or state consequence named

## Report
- [ ] Invariant, interleaving, final state, fix - in that order
- [ ] Duplicate check done (disclosed reports, known issues)
- [ ] No severity grade in the body; facts and limits only
