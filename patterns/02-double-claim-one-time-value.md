# Double-claim / double-spend of one-time value

## Root cause

A coupon, voucher, gift card, referral credit, or one-time token is
marked used after the value is granted, or the used-check and the
grant are not atomic. Parallel redemptions each see "unused" and
each collect the value.

## Detection

- Every redeem/claim/activate endpoint for one-time value.
- Check whether the same code also races across endpoints (web +
  API + mobile) that share the table but not the lock.
- Idempotency keys: present? Keyed on what - request, account, or
  the code itself? A fresh key per request defeats the control.

## Proof bar

One code, N parallel redemptions, grants received counted in
numbers (credit total vs face value), final code state. Repeat
with a second fresh code to show it is not a one-off.

## Fix

Atomic claim: single conditional update that flips unused -> used
and grants only to the winner; unique constraint on redemption.
Idempotency keyed on the code, not the request.
