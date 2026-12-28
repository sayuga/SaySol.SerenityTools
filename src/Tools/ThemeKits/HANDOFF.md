# Private staging and consumer handoff

**Hold all application installation.** These npm artifacts are independently consumable by isolated package tests. The production catalog remains at implemented 0.2.0. The developer snapshots do not change any consumer's acceptance or release status.

## Verify and reproduce

1. Verify the packet hash from the delivery message, then run `sha256sum -c SHA256SUMS` in the extracted directory. Compare source and package pins in REPORT.md. Reject altered bytes or an unknown source. No version is published.
2. Clone the included history with `git clone ThemeKits.bundle producer`. In an isolated environment with Node 24.22.3, npm 11.19.1, Python 3.12 and the requirements in producer/tools, run `bash reproduce.sh "$PWD/producer"`. The script clones both exact commits, validates both target overlays against the repository schemas, compiles with locked TypeScript 5.9.3 and compares npm bytes. It also tests refusal by the ordinary resolver and checks the public API in empty npm projects. Do not rebuild 0.2.4 from a later branch tip.
3. Each archive contains MIT licensing, ESM, declarations, CSS, source, build lock and two exact catalog/manifest pairs. Keep each pair together. No host npm or NuGet dependency is added by ThemeKits. Do not copy the 10.5.2 experiment's dependency pins to a consumer. The separate ImageSharp license is included for review of that experiment only.

## Isolated proof

Use the operator guide in producer/src/Tools/ThemeKits/OPERATOR.md for stock generation, paired SQLite databases and Windows/VS2026 steps. Use separate CLI homes and clean disposable Git repositories. For 10.23.0, fresh.lock.json is the NuGet lock. Compare the official template hashes in environment.txt. Never launch the held 10.5.2 derivative without resolving licensing, rescanning and obtaining a clean build. A patched derivative cannot establish stock proof.

The commands directory records this session's procedure. Paths, ports, trusted journal, pinned host HEAD and the separate local evidence directory bind it to a single experiment. It is not a general installer. The password literal for the synthetic account was replaced in the exported browser scripts by SYNTHETIC_PASSWORD. The receipt validator used build, dashboard and synthetic persistence checks. UI acceptance was separately logged. A new sandbox requires its own baseline and reviewed plan. Require exclusive access and reject drift or pre-existing metadata. Retain archives and receipts externally.

For a permitted sandbox use the exact manifest. The asset is copied from package/src/themes.css to Proof.Web/wwwroot/saysol-themekits.css. Require a unique Base anchor and one html opening in each layout. Reject existing data-saysol-theme or data-bs-theme bindings. 0.2.4 sets both attributes from one allowlisted host setting. The transient TypeScript applyTheme helper alone does not change Bootstrap mode or persist selection. Set SaySol__Theme to light, dark, logistics or future in the process environment and restart. Clear the variable to disable without uninstall. Restore it to re-enable. Check local CSS ordering, focus, selection, grid, form and native navigation. Stop if stored choices, generated files or unrelated paths would change.

Check the previous receipt and exact before/after hashes before upgrading, rolling back or removing. Stage inverses in .saysol/transactions. Restore the full prior state on failure. Verify a trusted journal before recovery. Only a missing owned CSS file was approved for repair in this experiment. Preserve modified files and stop for review. Reverse exactly the inserted blocks, remove only the matching stylesheet and metadata, then compare the control tree and check native appearance. Keep user settings.

## Independent consumer gate

After a separate verification and distribution decision, obtain both exact approved archives from authorized staging and use a fresh pinned application derivative. Follow IMPORT-PROMPT.md and record schema-valid host facts. Run `python tools/resolve_install.py --catalog catalog.yaml --host facts.json --select saysol.serenity.theme-kits`. Stop on refusal. Current normal resolution must refuse. A dry run performs no writes. The experiment accepts only Proof.Web and cannot be retargeted by changing a version string. Independent host acceptance requires a reviewed importer and the full TK-01–12 matrix including security, accessibility, interruption, rollback, removal, reinstallation and IDE evidence. No consumer change was made.
