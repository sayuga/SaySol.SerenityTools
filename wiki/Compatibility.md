# Compatibility

## Supported baseline

| Lane | Serenity baseline | Runtime | Purpose |
| --- | --- | --- | --- |
| Primary target | 10.24.0 | .NET 10 | Exact stock control for new development |
| Previous evaluations | 10.23.0 and 10.5.2 | .NET 10 | Historical evidence only |
| Historical | Earlier versions | Not tested | Source interpretation and provenance only |

Compatibility is asserted per capsule, not globally. A successful framework-
light build does not prove that a Serenity endpoint, handler, grid, dialog, or
registration API works in the same lane.

## Evidence labels

- `planned` — intended support that has not been demonstrated.
- `source-verified` — compared with pinned official source but not run in a host.
- `verified` — compiled and behaviorally exercised in the stated host.
- `incompatible` — known to require material redesign.
- `historical` — retained for provenance, not supported use.

Exact build evidence belongs in each tool's evidence ledger. Compatibility
ranges are narrowed when either boundary lacks evidence.

The active catalog admits only exact 10.24.0. A new version requires a
separate decision, pinned dependencies and fresh proof. Prior implementation
ranges and inventories retain their original meaning. They do not authorize
installation or imply qualification against the new target.
