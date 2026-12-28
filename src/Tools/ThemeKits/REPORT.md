# ThemeKits qualification checkpoint • 2026-12-28 UTC

**Hold at implemented. No consumer installation.** The owner approved two exact proofs, never a wider range. Assignment 2c7ebe23329f6cbcc405fb53b35ebb7dc49eec1a. Producer base 1b2a11ce42421e4a58d43f4babc4b8f6d0639d26. Branch qualification/themekits-reference. See OPERATOR.md for reproduction, Windows and consumer gates.

| npm candidate | Source | SHA-256 |
|---|---|---|
| @saysol/serenity-theme-kits 0.2.1 | c422b7a34ecc60d79c0505a3e59ed914516e162e | d6a6492643110122547e3db9a268bc19417904b60bd873bb2ec2c69a9478fe21 |
| @saysol/serenity-theme-kits 0.2.2 | 0153b8920991fb72f28059fd01fbc3e6aa5491c1 | 405446afade1838a862081371b56cca93ba7ec552ae6541ce386555f7af759b4 |

All tests use environment.txt. Versioned inventories, per-version receipts and locks map changes to exact source and manifest. Logs and timestamps are indexed by filename in times.txt using evidence file modification time where individual commands lacked a clock. The successful generation commands follow rejected --no-restore and duplicate template cache attempts in the logs. Separate CLI homes resolved the latter. Linux x86_64, .NET 10.0.405, Node 24.22.3, npm 11.19.1, Chromium 156. Tagged source paths and approval preflight are in src/Tools/ThemeKits/QUALIFICATION.md. External version-matched documentation review is incomplete.

## Stock hosts

Official Serene.Templates 10.23.0 stock local commit aa6b992cdbcf9197cfcebe738d8b5244f2565494. Locked post-build control 5a104320892720b701688842e89d24251a395fa0 includes two generator changes (generated.diff) and the NuGet lock. Official 10.5.2 local commit 1066afe33271bac82914c52af7a782f705b933f7. These local derivative identifiers have tree inventories in the packet. They are not upstream GitHub refs. The unvalidated repository scaffold, 10.5.2 evidence and active policy remain unchanged.

10.5.2 TK-01 BLOCKED before execution. TK-02–11 NOT RUN on this host. TK-12 resolver rejection only. Both restores completed. 10.5.2.log records seven NuGet warnings including four high severity across SixLabors.ImageSharp 2.1.13 and System.Security.Cryptography.Pkcs 10.0.0. 10.5.2.audit.json identifies dompurify 3.4.14 high and moment 2.30.1 moderate. No remediation applied to stock. 10.23.0 npm audit reported zero and its Release build had zero warnings. These are point-in-time results.

## 10.23.0 producer checks

Each status covers only the stated evidence. No inferred acceptance across versions. Files named after browser states include logs and screenshots. commands/check.py tests local sign-in, dashboard, computed tokens before and after reload, viewport capture and synthetic Northwind category CRUD via the authenticated service. Browser requests outside loopback were blocked. This does not certify CSP. The baseline used the same login and service logic with a retained category between processes.

| Check | Status | Expected and observed |
|---|---|---|
| TK-01 | PASS | Stock build, sign-in, dashboard, creation, update, restart, read and deletion succeeded. build.log, baseline.png, crud.log, restart.log. Initial create returned ID 9 in the interactive session, its response was not archived. |
| TK-02 | BLOCKED | 0.2.1 installed from pinned archive. installed.diff, install.log and receipt record the bounded changes. Build-only receipts are sandbox observations. Full host-facts planning, validation before final success and general transaction safety remain open. |
| TK-03 | BLOCKED | teal and reenabled show selection across reload and restart, CSS after site.css and native controls. No frame-level startup-flash proof. |
| TK-04 | PASS | disabled and reenabled show empty selection with stylesheet retained, then Logistics restored by host environment. Both CRUD runs passed. |
| TK-05 | BLOCKED | lifecycle.log verifies repeat install preserved six hashes. No approved repair executed. |
| TK-06 | BLOCKED | 0.2.2 copper shows revised header stripe and navigation tint. Upgrade build, authenticated CRUD and unrelated file preservation passed. No enduring business fixture checked across the upgrade. |
| TK-07 | PASS | Pinned 0.2.1 rollback restored the four managed file hashes, dashboard selection and CRUD. lifecycle.log and rollback.png. Rollback browser log reused the build log name. The rollback receipt was not separately archived. |
| TK-08 | BLOCKED | Forced exit 77 after the first upgrade write, journal recovery and six exact hashes passed. negative.py injected read-only faults for conflicts, dependency drift, metadata, discovery and path resolution plus a real corrupted archive. Physical symlink and concurrent-write coverage incomplete. |
| TK-09 | PASS | Removal build, empty tracked diff, absent managed files and metadata, retained keep.txt and native CRUD passed. Empty metadata directories may remain. See lifecycle.log, removal.log and removed.png. |
| TK-10 | BLOCKED | Both npm packages reproduced byte for byte in clean clones and imported independently. Reinstall in a second fresh stock host NOT RUN. |
| TK-11 | FAIL | 0.2.2 light, dark, copper and future desktop/mobile states all loaded. Dark and Future sidebar text is poorly legible. 0.2.1 exercised Logistics only. Full focus, dialog, grid, form, responsive, chart and CSP acceptance outstanding. |
| TK-12 | BLOCKED | reproduce.log shows two 18-test passes, validation, exact package tests, all four overlay rejection checks and four out-of-lane controls. Verified resolution unauthorized. Windows and VS2026 NOT RUN. |

## Decision queue and remediation

1. Security gate. Approve a separately pinned remediation experiment for the four affected 10.5.2 dependencies, retaining stock locks and rescanning before startup, or keep the lane blocked. Patched evidence cannot substitute for stock acceptance. No change to the active target is proposed.
2. Keep both candidates immutable. The stock 10.23.0 style/theme.css fixes normal sidebar links at #2d3542. Against the two new pane colors, calculated source ratios are 1.18 and 1.42 (contrast.log), below 4.5 for ordinary text. Use scoped link and state colors in a new version and verify rendered contrast including icons, hover, focus, selected and nested menus. Token-only alternatives calculate 13.98 and 16.07 for normal text. These are calculations, not browser measurements.
3. Require independent review of transaction recovery, durable receipts, repair and a fresh-host repeat before maturity review. The single-instance runner assumes a trusted journal, exclusive writer and isolated metadata. Do not deploy it. Retain normal refusal and the explicit human gate. Keep production, publication and consumer approval separate.
