# SaySol Serenity Disposable Sandbox

## Primary control for Serene 10.24.0

Run `./sandbox/scripts/stock-control.sh /tmp/saysol-stock-001` from the
repository with SDK 10.0.405, Node 24 and npm 11. Use a new absolute
directory outside the checkout. The script verifies the official template
and npm lock digests, restores the NuGet lock and builds Proof.Web.
CI records build evidence only. No approved sandbox tag exists.

For runtime proof, commit the generated stock tree in a disposable local
repository. Use isolated SQLite files for Default and Northwind with
Microsoft.Data.Sqlite, no external services, and loopback only. Sign in to
the stock dashboard, create and update a synthetic category, restart the
process, then read and delete it. Archive the exact HEAD, logs, source hashes,
dependency reports and screenshots outside the instance. Stop on drift,
security findings or a failed baseline. No release authority follows.

## Historical scaffold only

The instructions below document the retired 10.5.2 experiment. Do not
instantiate it for current work. Its manifest, scripts and evidence remain
unchanged for provenance.

Canonical clean control host for capsule validation. The committed baseline
contains no SaySol capsules. This commit is a candidate scaffold, not a
validated Serene-generated baseline: generation and runtime validation require
the .NET 10 gate. See the Sandbox Testing Guide in the repository wiki.

Lifecycle: BASELINE -> VALIDATE -> INSTALL -> BUILD -> TEST -> VALIDATE CAPSULE
-> CAPTURE EVIDENCE -> DISPOSE.
