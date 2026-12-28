# ThemeKits remediation checkpoint • 2026-12-28 UTC

**Implemented, unverified. Keep installation and release blocked.** Draft PR #2 on qualification/themekits-reference extends b290959314fa51f46ac2f952a0a8e1ed41e49170. No stock or earlier package was revised. The approved isolated experiment did not relax the active baseline, normal import gate, or four-theme requirement.

| Private npm version | Producer source | SHA-256 |
|---|---|---|
| 0.2.3 | f8c83e3a78e9937a198d6e5d46b52d3c40a0f257 | 3520e669fd2a3077bbe5a3559ec675b7e3985a2ddb193d26ba86c434f3797e63 |
| 0.2.4 | f078cbd8a432e0689f6b7c34f53f5cafc66ec6af | e7f60db5adb46e8edeaa9f31030a2e2e96c4826e538e2baea3e8aeb82972dd40 |

0.2.3 pairs sidebar text and icons with pane colors, hover, focus and expanded-menu states. 0.2.4 also maps the host setting to native data-bs-theme at server render after 0.2.3 showed dim grid links. Prefer 0.2.4 for further isolated evaluation. The immutable 0.2.2 upgrade input is included for audit only. Both new packages were byte-reproduced, imported into empty npm projects and audited without reported findings. See both.log, inventories, pin-guard.log and HANDOFF.md.

## Owner decision on 10.5.2

Stock 1066afe33271bac82914c52af7a782f705b933f7 remains held with the prior security findings. Local experiment 221c4022a52cdf9b98ac8accb55ffc25058ece06 kept Serenity at 10.5.2 and pinned ImageSharp 3.2.1, System.Security.Cryptography.Pkcs 10.0.16, DOMPurify 3.5.2 and Moment 2.31.0. See patch.diff and the separate locks. npm audit and dotnet list package --vulnerable --include-transitive reported no known vulnerabilities at scan time. Restore passed. Build FAILED because ImageSharp requires a Six Labors license credential. No key was provided or purchased. No launch. Version 3.1.12 still triggered high-severity findings and was rejected before build. See build52.log, npm.json, scan31.log and ImageSharp-LICENSE.txt.

Authorize access to an appropriate license through secure build configuration, or retain the hold. No purchase, license bypass, exclusion or framework migration is authorized. A license would permit another build attempt only. Major-version runtime compatibility remains unknown. A successful derivative cannot replace stock evidence. TK-01 BLOCKED, TK-02 through TK-11 NOT RUN on this lane. TK-12 limited to package and resolver checks.

## Fresh 10.23.0

Linux x86_64, SDK 10.0.405, Node 24.22.3, npm 11.19.1 and Chromium 156. Official template control eb6f3046b316a7a7a6aad8bbde26494eefdd6255, locked post-generator HEAD 21e8c4596e187f1d9ceb19567db0648e8e46a17f. Host IDs are local fixture commits. See environment.txt, control.tree, fresh.log and fresh.lock.json. Browser logs contain UTC starts. times.txt indexes evidence modification times. commands records the isolated procedure. The original repository scaffold was not promoted.

| Check | Status and observed result | Evidence in remediation packet |
|---|---|---|
| TK-01 | PASS. Fresh locked Release build, local sign-in, dashboard, create, update, restart, read and delete using SQLite. A second category persisted during transitions. | fresh23/stock and restart logs and screenshots |
| TK-02 | BLOCKED for general use. A pinned trial planned, built and checked dashboard and persisted data before writing sandbox metadata. No general importer, portable host discovery or independent recovery journal authentication. | upgrade.log, upgrade-from.json, upgrade-to.json, v24.diff, v24.lock.yaml and v24.receipt.json |
| TK-03 | PASS in sampled Chromium reloads. All four 0.2.4 choices had expected theme and Bootstrap mode and a populated token in the first eight sampled animation frames. This cannot exclude a flash before sampling. | fresh23/ui-24-* |
| TK-04 | PASS. Clearing the preference removed active tokens while retaining one stylesheet. Restoring Future re-enabled dark mode with the same fixture. | fresh23/disabled.log and reenabled.log |
| TK-05 | PASS for the approved missing-file scenario. Same-version no-op, refusal on ordinary missing file, scoped repair restored seven hashes including unrelated data and metadata. | installed.sha, repair.log |
| TK-06 | PASS for staged upgrade and persistent fixture. 0.2.2 to 0.2.3 to 0.2.4. Each validated sign-in, dashboard and the same category. No schema operations. | upgrade.log, next24.log, initial24.log, fresh23/validate-* |
| TK-07 | PASS. Pinned rollback to 0.2.3 restored four payload hashes and prior source identity. | conclusion.log, rollback-build.log, rollback.receipt.json |
| TK-08 | Partial, BLOCKED for broader recovery. Forced exit 77 during rollback recovered all seven hashes. A physical symlink and user-modified CSS were refused. Prior checksum and discovery tests are retained separately. No multi-writer proof. | repair.log, conclusion.log, v24.sha |
| TK-09 | PASS. Both removals restored tracked files. Final verification confirmed no owned CSS, receipt, lock or loaded theme, retained keep.txt and native sign-in. The fixture was retrieved and deleted successfully. | remove23.log, remove24.log, conclusion.log and fresh23/removed.log |
| TK-10 | PASS for repeat installation on this fresh stock derivative. After removal, 0.2.4 reproduced its four managed file hashes and retained synthetic data. Both tarballs rebuilt identically from clean producer clones. No second independent consumer acceptance is claimed. | reinstall.log, reinstall.receipt.json, conclusion.log and both.log |
| TK-11 | Sidebar defect resolved in sampled states. Broader accessibility review remains BLOCKED. Both versions exercised all four choices. Native grid, new language dialog, keyboard focus, chart presence, mobile width and reload tested. No exhaustive keyboard, assistive technology, chart contrast, RTL or CSP certification. | fresh23/ui-* logs and images, tests.log |
| TK-12 | BLOCKED overall. Both exact private overlays per version rejected by ordinary resolution. Out-of-lane controls rejected. Schema and repository checks passed. No verified resolution authorized. Windows and VS2026 NOT RUN. | both.log, tests.log |

Minimum measured sidebar contrast for visible label, link and icon samples was 9.90 for Dark, 13.14 for Future, 13.95 for Light and 12.08 for Logistics. Measurements use computed foreground and nearest nontransparent background, not a pixel-level WCAG audit. Form appearance and chart readability still require human review. All captures used synthetic data and loopback with nonlocal requests blocked. No security or accessibility certification is implied.


## Evidence boundaries

This report supplements the earlier 0.2.1 and 0.2.2 checkpoint. The user approved separate dependency remediation and new immutable candidate work. The archived trial is scoped to one disposable host. The package and source checks are repeatable independently. Host scripts require the reviewed instance, its trusted metadata and baseline. Some repeated browser runs used the same validation filenames, so those files show the last invocation. Transition logs, digests and receipts are indexed separately. User-facing credentials are excluded. No prior baseline, catalog maturity or release was changed.
