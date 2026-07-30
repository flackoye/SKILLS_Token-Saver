# Naming and comments

Apply conventions in this order:

1. Repository instructions and enforced tooling.
2. Existing local conventions in the touched module.
3. Language ecosystem conventions.
4. The defaults below.

Do not rename unrelated code merely to apply these defaults.

## Naming defaults

- Name by domain responsibility: `RefundPolicy`, `calculate_tax`, `payment_gateway`.
- Use verbs for operations and nouns for values, types, and modules.
- Include units or representation where ambiguity is costly: `timeout_ms`, `gross_amount_cents`.
- Use symmetric names for symmetric operations: `encode`/`decode`, `subscribe`/`unsubscribe`.
- Reserve broad names such as `utils`, `common`, `helper`, `manager`, and `data` for genuinely bounded concepts; otherwise choose the owned responsibility.
- Layer names describe roles, not importance: axioms, building blocks, flows, adapters/integrations.

## Comments contract

Comments explain information the code cannot express directly:

- why a constraint exists;
- which invariant must remain true;
- why an apparently simpler approach is unsafe;
- public API behavior, errors, units, side effects, and compatibility;
- temporary workarounds with a removal condition.

Do not narrate syntax or repeat the function name. Prefer clearer names and smaller units when a comment only explains what the code does.

## Examples

Bad:

```text
# Increment retry count
retry_count += 1
```

Useful:

```text
# Count the first attempt so metrics match the gateway's billing semantics.
attempt_count += 1
```

## Review questions

- Can a caller understand the contract without opening the implementation?
- Does the name distinguish this concept from nearby concepts?
- Would the comment remain useful after a harmless refactor?
- Does a comment describe current truth rather than project history?
- Is duplicated explanation better placed in a type, assertion, or test?
