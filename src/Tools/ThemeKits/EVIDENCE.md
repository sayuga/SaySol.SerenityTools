# Theme Kits evidence ledger

Evidence is additive. Passing the core checks below does not establish
Serenity-host compatibility or make the capsule installable.

## Core proof — 2026-09-24

- Repository commit: `78cce317912c089b41bc2998888b83d392753c7a`
- GitHub Actions run: <https://github.com/sayuga/SaySol.SerenityTools/actions/runs/35946788597>
- Repository contracts and manifest validation: passed
- Python capsule tests: passed (11-test repository suite)
- TypeScript 5.9.3 strict type-check: passed

The core proof covers compilation of the theme registry and selection API. The
repository tests also confirm that the unverified capsule remains blocked from
installation and declares no mutating host operations.

## Evidence still required

Neither Serenity lane has loaded the stylesheet in a real host. Asset ordering,
layout coverage, accessibility/contrast, persistence, no-flash startup, upgrade,
repair, and uninstall remain unverified.

## Private qualification checkpoint

Both exact targets remain unverified. See the [producer report](REPORT.md) for the 10.5.2 dependency hold, partial 10.23.0 lifecycle proof and failed sidebar contrast. No change to prior evidence.

## Remediation • 2026-12-28 UTC

The [follow-up matrix](REMEDIATION.md) records the sidebar correction, browser tests, scoped repair and lifecycle on a fresh 10.23.0 control. The separate 10.5.2 dependency experiment stopped at license validation. No maturity advancement.
