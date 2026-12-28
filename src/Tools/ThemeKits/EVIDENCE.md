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

## 10.24.0 preflight

Owner-selected primary version as of 2026-12-28. Historical 10.5.2 and 10.23.0
proofs remain separate. Tagged Serenity 0c0a6c2da50596f35f6157c16ea5dd8ef9007c13
(MIT) retains common-features/src/extensions/style/tokens.css and the native
Base + rtl stylesheet anchor. Official stock Proof.Web registers the native
SkiaSharp processor. No new image dependency or license credential required.
Stock 29d414e6df83c68f354281b2c1eeb2af54c7e69d, locked generator output
eaebdba7bd3818cd4cea8a1c833b2ae6a3ebc928. Browser sign-in, dashboard,
synthetic category CRUD and persistence across restart passed before edits.
The application still requires a scoped plan and unverified maturity gate.

The [10.24.0 report](SERENE-10.24.md) records both private package runs, recovery, repeat installation and the outstanding verification gates.
