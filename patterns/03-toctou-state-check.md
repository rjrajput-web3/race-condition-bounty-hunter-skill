# TOCTOU: state checked, then changed before use

## Root cause

Authorisation, ownership, price, or eligibility is checked at time
T, but the action executes at T+delta against changed state: the
item was transferred, the price updated, the role revoked, the
cart total changed. The check was true when made and false when
used.

## Detection

- Multi-step flows: validate -> confirm -> execute, especially
  where the middle step is slow or user-controlled.
- Price/quote flows: quote locked at check, charged at execute
  with no re-validation.
- Permission changes racing an in-flight privileged action.

## Proof bar

Timeline with timestamps: state at check, the change you made
(with your own second test account/session), state at execute,
and the concrete gain. Both accounts yours; no real user touched.

## Fix

Re-validate inside the same transaction as the action, or bind
the check to a version/ETag and fail if it moved. Shorten or
remove the gap between check and use.
