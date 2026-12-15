# Report Template: Race Condition

## Summary
One line: which invariant breaks, on which endpoint, with what gain.

## Invariant
What must stay true (balance >= 0, coupon spends once, limit holds).

## Steps
1. Test account setup and starting state (numbers).
2. The exact request sent in parallel (method, path, body shape).
3. Parallelism used and how requests were synchronised.
4. Sequential control: same requests one-by-one, refused.

## Result
- Requests sent / succeeded:
- Final state (balance, total granted, end state):
- Hit rate across runs:

## Impact
Concrete consequence in numbers. State limits honestly (window
size, values needed, account requirements).

## Fix
Atomic conditional update / row lock / compare-and-swap on state /
account-level counter, plus a parallel-request regression test.
