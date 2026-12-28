# Serene 10.24.0 primary target • 2026-12-28 UTC

**Implemented. Ordinary installation remains blocked.** The owner selected
10.24.0 after checking the official stable Serene.Templates and Serenity.Net.Web
feeds. This replaces the earlier two-version proof requirement. Historical
10.5.2 and 10.23.0 evidence remains intact. The old ImageSharp experiment
is closed as a prerequisite. No package, release or sandbox tag is promoted.

| Private npm | Immutable producer commit | SHA-256 |
|---|---|---|
| 0.2.5 | db436cebcdd29d90252c47d36ea9b4303d1ec676 | 0a772fda65131d6b93028cae65f83f58a9cd2b1ba275be6eb99167c505ffa83d |
| 0.2.6 | f7e9020ea548d0d6330f372a6eaf4174d4dafdd6 | a5541b854e149449ee656d3680d284af388bf3dbc121a15779e8a4366f5e9cf5 |

Use 0.2.6 for further isolated evaluation. The Logistics accent changes from
copper to teal and the selected navigation tint changes with it. The component
API, four choices and native fallback remain available. No ThemeKits runtime
packages, database migrations or persistence writes were introduced.

## Evidence guide

The companion packet contains the two tarballs, Git bundle, locks, inventories,
logs, screenshots and commands. Verify SHA256SUMS. Clone ThemeKits.bundle as
producer. From the packet directory, with tools/requirements.txt installed,
run `bash reproduce.sh "$PWD/producer"` to rebuild both packages from clean
checkouts, compare bytes and exercise private imports and resolver rejection.
Historical trial scripts are records, bound to the exact local paths and HEAD.
Do not point them at consumer projects. The browser script in the packet reads
the synthetic password from SYNTHETIC_PASSWORD. No credentials are supplied.

The official MIT Serenity tag points to 0c0a6c2da50596f35f6157c16ea5dd8ef9007c13.
Stock local fixture commit 29d414e6df83c68f354281b2c1eeb2af54c7e69d and
locked post-generator commit eaebdba7bd3818cd4cea8a1c833b2ae6a3ebc928
identify the disposable control only. See environment.txt, generator.diff,
control.tree and the two dependency locks. Linux, .NET SDK 10.0.405,
Node 24.22.3, npm 11.19.1 and Chromium 156 were used. Browser log starts
are UTC. times.txt records file modification times separately. Validation
screenshots and logs with a reused state name show the latest invocation.

## Results and limits

| Check | Outcome | Evidence in the packet |
|---|---|---|
| TK-01 | PASS. Official stock Release build, native login, dashboard, SQLite category create/update, restart, read and delete. A second independent build used the committed control script. | restore.log, build.log, ci.log, stock24/stock.log and restart.log |
| TK-02 | PASS for the bound producer trial only. One CSS asset, three anchored insertions, receipt and lock after build, sign-in and fixture validation. No general importer qualification. | run.log, managed.diff, first and second receipts and locks |
| TK-03 | PASS for both versions in sampled Chromium reloads. Four choices matched the expected server selection, Bootstrap mode and populated primary token during the sampled frames. No claim about frames before measurement. | stock24/ui-*.log |
| TK-04 | PASS. Disabled selection cleared both values and active tokens while keeping the stylesheet. Re-enabling Future restored dark mode and fixture access. | stock24/disabled.log and reenabled.log |
| TK-05 | PASS for repeat install and approved missing CSS repair. Hashes including the unrelated file and metadata matched. | installed.sha and repair.log |
| TK-06 | PASS on retry. 0.2.5 upgraded to 0.2.6 with the same synthetic category. | initial.log, upgrade.log and initial26.log |
| TK-07 | PASS. Rollback restored 0.2.5 source, CSS, all three layouts, lock and persistent category. | rollback.receipt.json, rollback-build.log and conclusion.log |
| TK-08 | PASS for tested interruptions, valid journal recovery, real symlink and modified-file refusal, corrupt archive and simulated missing locks/ambiguous target. Broader transaction safety remains open. | repair.log, negative.log, run.log and conclusion.log |
| TK-09 | PASS. Both removals restored the tracked control and retained keep.txt. Final sign-in showed no loaded capsule stylesheet or active choice. The synthetic category was retrieved and deleted. | conclusion.log, remove25.log, remove26.log, stock24/removed.log |
| TK-10 | PASS on this fresh derivative. Clean-clone rebuilds matched both archives. Reinstallation after removal reproduced the 0.2.6 payload and lock with the same fixture. | reinstall.log, reinstall.receipt.json and reproduction.log |
| TK-11 | BLOCKED for comprehensive accessibility. Eight browser runs passed sampled sidebar contrast (minimum 9.90 to 1), focus outline, chart presence, native grid and dialog opening and 390px width tests. RTL, screen reader, complete keyboard navigation, chart contrast and full CSP review remain open. | stock24/ui-* logs and screenshots, sidebar.json |
| TK-12 | Normal resolver refusal, both package rebuilds, schemas, core proofs and TypeScript passed. A verified installation is unauthorized. Windows/VS2026 NOT RUN. | tests.log, reproduction.log, core.log and validation.log |

The initial upgrade timed out at a 4.5 second browser wait. The trial restored
all seven hashes, including the old lock and receipt (timeout.log and
after-timeout.log). One retry had an unset log destination and stopped before
apply. The next run used the correct evidence directory and a 30 second
browser timeout with an explicit dashboard wait. No host code changed to
make validation pass.

The runner assumes exclusive access and a trusted journal. Independent
review of concurrency, journal integrity and application-specific integration
remains necessary. See [operator and consumer handoff](HANDOFF.md) and the
[stock license review](../../../docs/reference/dependency-review.md).

## Native integration review

The [official tagged release notes](https://github.com/serenity-is/Serenity/blob/0c0a6c2da50596f35f6157c16ea5dd8ef9007c13/CHANGELOG.md)
describe CSS caching across restarts and changes to Base script contents.
The [Serenity.Extensions tokens](https://github.com/serenity-is/Serenity/blob/0c0a6c2da50596f35f6157c16ea5dd8ef9007c13/common-features/src/extensions/style/tokens.css)
document site overrides after the native theme. Stock Serene still uses the
Base + rtl style bundle in _LayoutHead. The candidates load local CSS after
that bundle with ResolveWithHash. They do not change script bundles or
use premium theme selectors. Native Bootstrap mode and the capsule selection
come from one allowlisted host setting on both root layouts. No third-party
theme asset was copied.
