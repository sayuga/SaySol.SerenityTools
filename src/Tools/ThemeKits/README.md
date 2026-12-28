# Theme Kits capsule

Catalog control version: 0.2.0

Primary target: Serene 10.24.0 only. Private engineering candidates 0.2.5 and 0.2.6 remain unverified. See [current operator handoff](HANDOFF.md).
Maturity: implemented TypeScript/CSS core; not Serenity-host verified

Theme Kits supplies semantic design tokens and four initial visual kits: Light,
Dark, Logistics, and Future. Themes are applied through a stable
`data-saysol-theme` attribute and CSS custom properties, keeping host components
and the Widget Library independent from hard-coded palette classes.

The core does not replace Serenity layout markup, inject HTML, or store a user's
selection. Host integration must decide whether selection is fixed, per-user,
or centrally configured and must avoid a flash of the wrong theme during load.

No code has been promoted to `Serenity.SaySolShared`; this capsule is the sole
owner of theme selection today.

See `EVIDENCE.md` for core test results and the remaining host-validation gap.

## Private reference qualification

The earlier experimental targets were 10.5.2 and 10.23.0. Both private candidates remain blocked. See the [checkpoint](REPORT.md), [operator guide](OPERATOR.md) and [candidate notes](CANDIDATE.md). The root catalog remains the original control. Use pack.py only from a clean checkout of the exact candidate SHA. proof.py.txt records the disposable instance experiment and must never be used as an application installer.

## Remediation checkpoint

See the [0.2.3 and 0.2.4 results](REMEDIATION.md) and [private staging handoff](HANDOFF.md). The earlier control remains active. The compiled npm exports are built by pack.py at the pinned package commits. The archived trial.py.txt records one reviewed disposable run and is unsuitable for ordinary installation.
