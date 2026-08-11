# Four-layer architecture

Use these layers for new projects, new bounded modules, or an explicitly approved refactor. Existing architecture wins by default.

## Layer contracts

| Layer | Responsibility | May depend on |
|---|---|---|
| L0 Axioms | Domain types, constants, invariants, stable contracts | Standard library and L0 |
| L1 Building blocks | Focused reusable components with independently testable behavior | L0 and L1 |
| L2 Flows | Orchestrate building blocks for one use case | L0-L2 |
| L3 Diplomacy | Cross-module workflows, API/CLI/UI, persistence, and external adapters | L0-L3 |

Dependencies point from higher layers toward lower layers. L0 must not import L1-L3; L1 must not import L2-L3; L2 must not import L3.

## Boundary test

Before creating a file or module, answer:

1. What single responsibility does it own?
2. What public contract lets callers use it without reading its internals?
3. Which lower-level contracts does it depend on?
4. Can it be tested without constructing unrelated upper layers?

If these answers are unclear, do not create the boundary yet.

## The 200-line rule

Two hundred lines is a review threshold, not a hard architectural law. When a source file crosses it:

1. List its responsibilities.
2. Split only if at least two responsibilities have independent reasons to change.
3. Keep cohesive tables, generated declarations, protocol schemas, and tightly coupled state machines together when splitting would hide the contract.
4. Prefer a small number of named modules over many one-function files.

Never split into arbitrary line ranges or create four folders merely to claim four-layer compliance.

## Compatibility rule

- Preserve established package names, dependency injection, and test layout in existing repositories.
- Map existing concepts to L0-L3 mentally before adding new top-level directories.
- Introduce physical layer directories only for greenfield work or an approved module-level migration.
- Do not rename or move unrelated files.

## Typical placement

- Money, identifiers, error contracts, invariants: L0.
- Parser, validator, calculator, repository interface: L1.
- Checkout, refund, onboarding, reconciliation use case: L2.
- HTTP handler, database adapter, event bridge, cross-domain coordinator: L3.

## Warning signs

- L0 imports a controller or database adapter.
- An L3 handler contains reusable domain calculations.
- L2 directly embeds vendor-specific transport logic.
- `utils`, `common`, or `manager` collects unrelated building blocks.
- Splitting increases the number of files a reader must open to understand one invariant.
