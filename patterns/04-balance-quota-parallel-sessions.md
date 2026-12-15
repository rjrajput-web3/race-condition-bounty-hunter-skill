# Balance / quota race across parallel sessions and endpoints

## Root cause

The limit is enforced per session, per endpoint, or per instance
instead of per account. Two sessions, web + API, or two regions
each stay under their local limit while the account total sails
past it. The invariant lives at account level; the check does not.

## Detection

- Same action reachable via multiple routes (web, API, mobile,
  GraphQL + REST): race across routes, not just within one.
- Quotas counted in cache with TTL instead of the source of truth.
- Free-tier / trial limits: parallel signups or parallel usage
  from one account across sessions.

## Proof bar

Account-level invariant stated, per-route counts, account total
in numbers vs the limit, sessions/routes used. Show the same
total is refused when sent sequentially.

## Fix

Enforce at the account level in one place: atomic counter in the
source of truth, shared across routes and instances. Cache is a
hint, never the enforcement.
