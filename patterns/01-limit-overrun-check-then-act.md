# Limit overrun: check-then-act without a lock

## Root cause

The endpoint reads a balance or limit, checks it, then writes the
result as separate steps with no lock or atomic update. Parallel
requests all pass the check against the same starting value, so the
total withdrawn/transferred exceeds the balance or daily limit.

## Detection

- Find check-then-act pairs: read balance -> compare -> debit;
  read count -> compare to limit -> increment.
- Two-step flows widen the window: a slow step (email, webhook,
  external call) between check and write is a gift.
- Test with N parallel identical requests from one test account,
  synchronised as tightly as the client allows.

## Proof bar

Starting balance/limit, N parallel requests, how many succeeded,
final balance in numbers (negative, or total out > limit), and the
hit rate across at least 3 runs. Small values, test account only.

## Fix

Atomic conditional update (debit only where balance >= amount),
row lock held across check and write, or serialisable transaction.
Add a parallel-request regression test.
