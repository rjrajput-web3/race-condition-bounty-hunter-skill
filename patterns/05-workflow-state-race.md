# Workflow state race: parallel transitions skip a step

## Root cause

A state machine (order, approval, KYC, payout) allows transitions
that are each legal from the current state but illegal together:
approve + cancel, pay + refund, verify + change-details. Fired in
parallel, both succeed and the object lands in a state the
workflow was built to prevent - paid and refunded, approved
without review.

## Detection

- Map the state machine: which transition pairs must be mutually
  exclusive?
- Fire exclusive pairs in parallel from two sessions of your test
  accounts; watch final state, not just status codes.
- Steps gated on a flag another request can flip mid-flight.

## Proof bar

State diagram or transition list, the parallel pair, both
responses, final state screenshot/record, and the money or access
consequence in numbers. Sequential control: second transition
refused.

## Fix

Compare-and-swap on state (transition only from expected state,
atomically), optimistic locking with version, or a single-writer
queue per object.
