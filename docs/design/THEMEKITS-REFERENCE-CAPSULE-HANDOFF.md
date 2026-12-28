# Codex execution handoff — ThemeKits reference capsule

**Owner direction:** approved 2026-12-27 (Eastern). **Status:** authorized isolated development and qualification; no release, verified maturity claim, or production installation is granted by this handoff. **Owning repository:** `sayuga/SaySol.SerenityTools`. This assignment is a producer-side engineering plan, not an installation prompt for an unverified capsule.

## 1. Mission and scope

Develop and qualify ThemeKits as SerenityTools' first reference capsule for independently versioned, reusable component delivery. Demonstrate the complete controlled lifecycle in a clean Serenity host. A visually distinguishable professional theme is the initial functional demonstration; the primary result is repeatable, secure install, operation, upgrade, rollback, and removal without destabilizing the host or unrelated modules.

Follow Serenity Native First: use documented native Serenity extension mechanisms and a narrow adapter where necessary. The owner intends to rely on Serenity as the primary framework for approximately 12–24 months. Prioritize stability, security, maintainability, modularity, reproducible packaging, and compatibility. Do not build a parallel framework, broad theme marketplace, or speculative shared platform.

This repository owns the capsule's source, catalog entry, manifest, packaging, versioning, test evidence, lifecycle contract, and producer qualification. Independent consuming applications own integration and host acceptance. Do not modify a consuming repository, its baseline, data, or release status. No other capsule development is authorized except minimal essential shared lifecycle work under the scope boundaries below.

## 2. Read and reconcile before changing anything

- Inspect repository and nested agent/contributor instructions, exact HEAD, branch/tag state, current worktrees and open changes. Preserve existing owner/contributor work, history, branches, releases, and prior compatibility evidence. Work on a new isolated implementation branch and in disposable sandbox directories. No force pushes or edits to unrelated projects.
- Read [development guide](../DEVELOPMENT.md), [root README](../../README.md), [catalog](../../catalog.yaml), [compatibility matrix](../reference/compatibility-matrix.md), [capsule architecture](../architecture/capsule-model.md), [manifest installation](../architecture/manifest-installation.md), [import orchestration](../architecture/import-orchestration.md), [disposable sandbox](../architecture/disposable-sandbox.md), [root import prompt](../../IMPORT-PROMPT.md), schemas, resolver and its tests, sandbox scripts and wiki guide. Inspect the complete ThemeKits source, [manifest](../../src/Tools/ThemeKits/capsule.yaml), [README](../../src/Tools/ThemeKits/README.md), [install prompt](../../src/Tools/ThemeKits/INSTALL-PROMPT.md), [evidence ledger](../../src/Tools/ThemeKits/EVIDENCE.md), package metadata, tests and relevant wiki.
- Verify upstream native theming extension points using tagged Serenity source and matching official documentation. Record source/license provenance and identify what stock Serene already supports. Do not reproduce premium templates or third-party themes.
- Inspect actual implementation capabilities, not just documentation. Record preflight findings and discrepancies in the qualification record before edits.

### Known initial state (documentary observation; recheck HEAD)

| Item | Existing state |
|---|---|
| Catalog | 0.2.0; ThemeKits `saysol.serenity.theme-kits` version 0.2.0, `implemented`, npm delivery |
| Core | TypeScript/CSS semantic tokens, Light/Dark/Logistics/Future themes, `data-saysol-theme` selection; no host-owned persistence mechanism yet |
| Manifest | Planned compatibility range, no declared install files/edits/migrations, no validation commands, required host proof gate |
| Evidence | Core type-check and historical repository tests only; actual Serenity host asset loading/layout/persistence/no-flash/accessibility/upgrade/repair/removal not established |
| Compatibility | 10.5.2 is documented initial active lane; broad 10.x planned range is not evidence. Current ThemeKits install prompt mentions both lanes; reconcile actual lane requirements rather than relaxing them |
| Resolver | Read-only dry-run resolver and manifest protocol, not evidence of a working transactional installer |
| Ownership | Exclusive `SaySol.ThemeKits` type-key and shared-merge `SaySol:Theme` configuration; verify claims before changes |

Retain historic themes and core interfaces unless a separately approved change is necessary. Initial reference demonstration is one distinctive theme; this does not authorize removing the other kits, dropping their existing regression checks, or claiming all four verified on the basis of one. If a new version still exposes all four, satisfy the existing all-four behavioral check or explicitly propose a narrowed candidate surface/manifest change for owner review before promotion. Do not silently weaken existing maturity or compatibility gates.

## 3. Qualification target and environment

- Official free Serene **10.23.0**, exact version pinned for the new evaluation; .NET 10, Node 24 LTS, npm, Visual Studio 2026. Preferred reproducible toolchain: .NET SDK 10.0.405, Node 24.22.3, npm 11.19.1. Verify availability/official support and record exact actual versions, OS, upstream source and package digests. If a required version is unavailable, report the blocker or request approval for a substitution; never silently change target.
- Use the repository's canonical disposable sandbox procedure. Start from a fresh official stock host; pin template generation and dependency restore; use disposable SQLite and synthetic fixtures only, local loopback. No real records, secrets, public listener, premium source or new paid dependencies. Capture baseline tree/hash, configuration provenance, build, sign-in/dashboard, CRUD and restart/persistence. A clean baseline PASS precedes capsule tests. Preserve logs before sandbox disposal.
- The 10.23.0 lane is a candidate qualification target, not an approved new blanket baseline. Preserve 10.5.2 evidence and test relevant prior-lane regressions as required by existing policy. Do not infer a version range from one version; validate bounds before claiming a range. Document source-verified, planned, verified, incompatible and historical separately. If policy/lane requirements conflict, surface and request owner decision rather than silently changing the compatibility matrix or skipping tests.
- VS2026/Windows physical acceptance is an explicit test item: execute only if actually available, otherwise supply exact runbook and mark NOT RUN; do not treat Linux automation as Windows/IDE proof.

## 4. Build the minimal independently consumable capsule

1. Review existing semantic-token registry and native Serenity theming hooks. Implement a single professional, distinctive visual theme for the reference lifecycle using native asset loading/selection and a narrowly scoped adapter if necessary; keep existing API and prior kits intact where practical. No modification of upstream framework source, generated files, business data/rules, identity, permissions, tenancy, database schemas or migrations. No runtime external services, tracking, remote assets/fonts or unnecessary JavaScript. Preserve native components, focus, controls, responsiveness, accessibility, and a safe stock theme fallback.
2. Choose and document supported host-owned preference/configuration for selection; persist across restart without new database migrations. Avoid startup flash where feasible using supported native hooks. Disabling the capsule must restore native appearance while retaining an installed package; re-enabling must be distinct from reinstalling. Do not invent unauthorized host configuration entries.
3. Complete schema-valid manifests and catalog metadata, ownership and bounded installation operations. Declare package ID/version/delivery, exact evidence-backed compatibility, license, required/optional dependencies, variables, supported host integration points, files, root edits, validation, human gates, receipts, inverse operations, upgrade/repair/uninstall strategy and write roots. No migrations in this capsule. Declare exact paths and anchors or structured keys, expected occurrence counts, conflict policy, and inverse operations. No arbitrary replacements, arbitrary scripts, unconstrained recursive copies, or generated-file editing.
4. Produce **two genuinely distinct immutable candidate versions** for upgrade/rollback. Proposed 0.2.1 and 0.2.2 are suggestions; inspect existing tags/catalog/package history before selecting unoccupied versions. Make a small visible theme revision so upgrade is demonstrable. Do not overwrite published versions or assume older versions were verified. Package via existing npm delivery approach; produce independently consumable tarballs, source commits, manifests, exact dependency lock or reproducible resolution, license notices, package inventory and SHA-256 digests. Use immutable references, not a mutable branch as a package version.
5. Reuse existing infrastructure. Implement only missing lifecycle behavior necessary for this capsule, in accord with current schema, resolver and development guide. Keep capsule-specific code in the capsule; promote into Shared only after documented shared-promotion criteria are satisfied. If a broader installer, schema redesign, or cross-capsule refactor is necessary, document the gap and seek approval before expanding scope.

## 5. Lifecycle and maturity controls

The ordinary importer must still reject any unverified or incompatible capsule. A candidate must not become verified merely to make it installable. If an isolated qualification route is necessary, design it for explicit disposable sandboxes, with clear scope and manifest operations, separate from normal install resolution. Respect existing human gates. No normal resolver bypass, no public production install override, no fake receipts. Test that normal production resolution fails closed for unverified entries. If a safe route cannot be implemented within scope, report the blocker.

The root resolver is read-only. Do not present a dry-run as installation. Reconcile actual transaction execution capability. Use manifest-driven planning and bounded changes:
- Verify target repo/HEAD and discovered variables, exact artifact digests, dependency compatibility, ownership/managed edits and preconditions. Stop on ambiguity, unsupported lane, checksum failure, collision, or unmatched anchor.
- List expected changes before apply, using the declared transaction directory. Obtain required human gates. Stage changes, validate path boundaries (including symlinks/path traversal), hashes, and inverse operations; apply atomically where feasible or demonstrate recoverable staged application. Never leave a successful receipt after failure.
- Track before/after hashes, exact source and package versions, target identity, ownership, managed inserted content, package dependencies, configuration keys, evidence and rollback instructions. Use the documented `.saysol/saysol.lock.yaml` and `.saysol/installed/` locations; record no secrets or user records. Commit successful receipts/lock only after validation. Make repeat install idempotent, and repair explicitly approved and scoped.
- Preserve unrelated app changes and preferences. If a managed edit conflicts with user modifications, stop and explain; never overwrite unrelated code or remove user-owned files. On uninstall, remove only declared owned files/insertions and unused dependencies; restore stock theme/fallback and preserve other host changes. Retain historical evidence outside transient host state.
- Verify interruption/failure recovery, including preservation of previous working version and absence of partial/false success receipts. Prove exact package version rollback and clean reinstallation.
- A verified maturity recommendation requires actual host evidence for every claimed feature/lane and applicable existing acceptance criteria, not just tests of a mock host. Follow all approval requirements. If any mandatory gate is incomplete, keep the affected candidate unverified and report why. No production publication or release promotion without separate owner approval.

## 6. Required acceptance matrix

Record each check with version, source/host SHA, artifact digest, exact commands, expected and actual result, evidence path, timestamp, toolchain and PASS/FAIL/BLOCKED/NOT RUN. Include automated tests where feasible and visual/manual evidence. Record exclusions and reasons, and distinguish full lifecycle tests from component unit tests.

| ID | Required check / expected result |
|---|---|
| TK-01 | Fresh official stock host builds, signs in, loads dashboard, performs native CRUD and persists across restart; baseline inventory and hashes recorded. |
| TK-02 | Host facts and dry-run plan resolve declared dependencies/operations without mutating host. Install exact candidate only through permitted isolated qualification method; theme available, only declared changes, successful receipt/lock after validation. |
| TK-03 | Activate theme, capture visible difference and verify active selection across restart/reload; native controls still work; verify stylesheet loading/order and no incorrect-theme startup flash. |
| TK-04 | Disable without uninstall; native fallback restored, package remains installed; re-enable cleanly. Verify app remains usable in both states. |
| TK-05 | Repeat same version install: no duplicate inserts, duplicate dependencies, receipts or drift. Exercise approved repair and verify no unrelated edit is overwritten. |
| TK-06 | Upgrade to separately packaged second version; visible revised appearance, exact pins and receipts, preserve unrelated app edits, native auth/CRUD and existing host data. |
| TK-07 | Roll back to exact first artifact; verify restored appearance, package identity, ownership/receipt and application functionality. |
| TK-08 | Simulate interrupted/failed install or upgrade; recover previous working state. Reject managed edit conflict, incompatible version, ambiguous target, missing dependency, tampered package/path escape; preserve user changes; no false success receipt. |
| TK-09 | Uninstall using manifest and receipt: stock appearance restored, only owned operations reversed, unused dependencies removed only when safe; compare host tree to baseline plus deliberate unrelated modifications. |
| TK-10 | Reinstall from immutable artifact in fresh host, compare repeatable state and rebuild from clean clone; native sign-in, dashboard, CRUD and persistence stable across entire lifecycle. |
| TK-11 | Existing manifest behavioral proof: keyboard focus, contrast, responsive layout, charts, dialogs, grids and forms; test all exposed themes or record owner-approved scoped version. Check native fallback, CSP/external asset behavior, dependency/security/license/integrity and existing API regressions. |
| TK-12 | Normal resolver rejects unverified entries and incompatible combinations; test permitted verified resolution when authorized, exact supported versions only, manifest/catalog/lock/receipt validation and docs reproducibility. Preserve prior lane policy and record Windows/VS2026 proof or explicit NOT RUN. |

Also execute applicable repository test suites, schema checks, lint/type-check, dependency restores/scans and package inspection on clean environments. Record reports, actual findings and remediation or holds. A clean scan is point-in-time evidence, not a guarantee of enterprise security.

## 7. Deliverables

Return an evidence packet with:
1. Exact branch/draft PR and immutable commits; candidate packages (both versions) and SHA-256 checksums, manifest/catalog/schema metadata, dependency pins/inventory and license notices.
2. Complete operator documentation: preflight, compatibility, installation, activation and persistence, disable/re-enable, upgrade, rollback, repair, uninstall, reinstall, troubleshooting, safe fallback; bounded integration instructions consistent with manifest, plus updated applicable wiki/docs.
3. Reproducible isolated sandbox and Windows VS2026 runbook; actual qualification results and test evidence indexed by TK-01–12. Include baseline/host diffs, owned files and configuration receipts, before/after screenshots (where applicable), failure-recovery logs and clear gaps.
4. Exact compatibility declaration separating verified from planned/source-verified/untested. List unchanged earlier compatibility evidence and necessary regression results. List dependency/security/license findings and outstanding risk gates.
5. Consumer integration handoff: artifact acquisition in authorized staging, exact identity/digest, prerequisites, normal resolver/install procedure, validation and independent host acceptance, rollback and removal. A consuming application must use a fresh pinned derivative and independently verify host integration; producer success is not consumer acceptance.
6. Proposed repeatable reference lifecycle standard for future SerenityTools capsules (not automatic adoption or blanket qualification of other tools), and an explicit owner decision queue.

## 8. Execution gates and reporting

- Authorized: isolated repository development, clean sandbox qualification, documentation and draft PRs; no changes to unrelated repositories or existing accepted baselines.
- Keep the owner informed with evidence and stop at explicit human/approval gates, scope expansion, unresolved candidate qualification blockers or security concerns. Continue safe independent tasks where possible.
- Once all mandatory criteria pass, present the accurate maturity recommendation and evidence; promote to verified only following actual documented requirements and any required approvals. Separate verification, staged artifact availability and release/publication.
- **Do not merge to main, promote releases/tags, publish to public package registries/production channels, authorize a consumer's release or change a consumer repository without separate explicit owner approval.** No automatic production publication.
- No fabricated evidence, inferred successful tests or claims of certified production readiness. Record every unmet gate as FAIL, BLOCKED or NOT RUN, as applicable.

## Short launch prompt for Codex

> Read this entire handoff, repository instructions, current catalog, ThemeKits implementation, manifests, installer protocol, sandbox and compatibility evidence. Execute the owner-authorized isolated ThemeKits reference capsule assignment in this repository. Target pristine official Serene 10.23.0/.NET 10/Node 24/VS2026 while preserving prior lane policy. Deliver two distinct independently versioned candidate packages and evidence for TK-01–12: manifest install, activation/persistence, disable/re-enable, idempotence, upgrade, rollback, conflict/recovery, clean uninstall and reinstall. Keep ordinary maturity enforcement fail-closed; do not bypass it or claim unrun tests. Preserve unrelated host changes; use native theming and minimal capsule scope. Follow human gates, stop for required approvals, return exact commits, artifact digests, qualification evidence, consumer handoff and outstanding owner decisions. No main merge, release promotion, production publication or consumer repository changes.

**Checkpoint:** documents intent and acceptance conditions only. No tests run, code changed, maturity advanced, packages published or host integration qualified by this documentation PR.
