# Compatibility matrix

Last reviewed: 2026-12-28

| Lane | Serenity baseline | .NET | Visual Studio | TypeScript registration | Support level |
| --- | --- | --- | --- | --- | --- |
| Primary target | 10.24.0 | 10 | 2026 | `static [Symbol.typeInfo]` | Primary and only active lane |
| Prior evaluation | 10.23.0 | 10 | 2026 | Static | Preserve experimental evidence only |
| Retired baseline | 10.5.2 | 10 | 2026 | Static | Historical security and license holds retained |
| Historical source | Other earlier versions | — | — | Varies | Provenance only |

## Compatibility labels

Each recipe and package must use one of these labels:

- `verified`: built and exercised in the stated host matrix.
- `source-verified`: checked against tagged upstream source, but not yet exercised
  end-to-end in a host application.
- `planned`: proposed compatibility that has not been demonstrated.
- `incompatible`: known not to work without material redesign.
- `historical`: retained only for provenance or conceptual value.

Version ranges are never inferred from a single successful version. A range is
published only after its lower and upper boundaries have been validated.

## Current constraints

- Serenity 10.0.0 is the first .NET 10 line and requires Visual Studio 2026.
- The catalog selects only stable 10.24.0. Individual capsule proof remains mandatory.
- Serenity 9.0 replaced decorator-first TypeScript registration with the static
  `Symbol.typeInfo` pattern. Decorators remained compatible but are deprecated.
- Serenity 10.5.0 introduced async request handlers and changed behavior
  interfaces. Handler and behavior extensions require a specific sync/async
  compatibility review.
- Serenity 10.5.2 introduced nullable annotation behavior in templates and
  generators. Generated-code expectations must account for the project nullable
  setting.
- Older proposed ranges in historical manifests confer no support. The exact
  catalog pin takes precedence. No capsule, sandbox tag or release is promoted.
