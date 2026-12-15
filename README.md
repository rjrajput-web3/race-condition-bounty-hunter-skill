# Race Condition Bounty Hunter Skill

An agent skill for auditing race conditions the way triagers judge
them: limit-overrun races, double-spend / double-claim, TOCTOU on
state checks, coupon and balance races, and parallel-request
authorisation gaps.

Most race write-ups are "send it twice, lol". This kit is a proof
chain: the invariant that should hold, the interleaving that breaks
it, a repeatable parallel harness, and the final state in numbers.
That chain is what separates a paid report from a "works as
intended" close.

## Quickstart

```bash
git clone https://github.com/rjrajput-web3/race-condition-bounty-hunter-skill.git
cd race-condition-bounty-hunter-skill
python3 -m unittest discover -s tests -v   # 6 self-tests
```

Then load `SKILL.md` into your agent, fill in
`templates/RACE-MAP.md` for the target, and run
`checklists/RACE-AUDIT-CHECKLIST.md` pattern by pattern.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | Agent workflow: map, race, mitigation hunt, prove, report |
| `patterns/` | 5 race patterns: root cause, detection, proof bar, fix |
| `checklists/RACE-AUDIT-CHECKLIST.md` | Run-before-you-report checklist |
| `templates/RACE-MAP.md` | Per-endpoint invariant / window map |
| `templates/REPORT-TEMPLATE.md` | Report shape with interleaving + final state |
| `tests/` | Self-tests for kit structure |

## The 5 patterns

1. Limit overrun: check-then-act without a lock (withdraw, transfer)
2. Double-claim / double-spend of one-time value (coupon, voucher, credit)
3. TOCTOU: authorisation or state checked, then changed before use
4. Balance / quota race across parallel sessions and endpoints
5. Workflow state race: parallel transitions skip a required step

## License

MIT. Test only systems you own or are authorised to test, with test
accounts and small values. Never race real users' money or quotas.
