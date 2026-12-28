# Serene 10.24.0 staging and integration

Only exact 10.24.0 is active. Preserve 0.2.1–0.2.4 and their evidence unchanged.
Use private 0.2.5 and 0.2.6 for the reviewed proof only. Check the package
digests and source pins in [the qualification report](SERENE-10.24.md).
Each tarball contains one 10.24.0 folder with its own catalog and manifest,
MIT license, ESM, declarations, source, CSS and build lock. There are no
ThemeKits runtime dependencies. Never use a mutable branch as a package pin.

## Stock validation and Windows acceptance

On Linux follow the stock-control.sh procedure in the sandbox guide. On Windows
use a clean profile, Visual Studio 2026 with the ASP.NET workload, SDK 10.0.405,
Node 24.22.3 and npm 11.19.1. Record all versions. In a new working directory
download Serene.Templates.10.24.0.nupkg from NuGet and compare Get-FileHash
against the SHA-256 in sandbox/scripts/stock-control.sh. Use a fresh CLI home.

    dotnet new install ./Serene.Templates.10.24.0.nupkg
    dotnet new serene -n Proof -o host
    cd host/Proof.Web

Compare the npm lock digest with the stock script. Copy the reviewed
sandbox/serene-10.24.0.lock.json as packages.lock.json. Run the following.

    npm ci --ignore-scripts --no-audit
    npm audit
    dotnet tool restore
    dotnet restore --locked-mode
    dotnet list package --vulnerable --include-transitive
    dotnet build -c Release --no-restore

Review all audit findings. Record stock and generator hashes separately.
Open the generated solution in VS2026 and repeat the Release build.
For each of Default and Northwind use Microsoft.Data.Sqlite and a separate
temporary file through Data__Default__ProviderName, Data__Default__ConnectionString
and their Northwind equivalents. Set ASPNETCORE_URLS to http://127.0.0.1:5224
and run dotnet run -c Release --no-build --no-launch-profile. Verify local
sign-in, dashboard, create and update a synthetic category, restart, retrieve
and delete it. Archive evidence before proceeding. No stock PASS means no edits.

## Isolated operations only

Require a reviewed plan on a clean disposable Proof.Web derivative. Verify
HEAD, package SHA, both locks, exact project and Razor anchors. Reject
symlinks, collisions, existing theme bindings or altered managed blocks.
Copy the single CSS file under wwwroot and insert one hashed local link after
the Base + rtl bundle. Apply the allowlisted theme and Bootstrap attributes
on the two layout root elements exactly as declared. Use the transaction
directory, exclusive access and trusted journal. Validate before recording
sandbox receipts and lock. The historical trial cannot authorize another host.

Hosts own SaySol__Theme. Set it to logistics, light, dark or future and restart.
Clear it and restart to disable without removing the asset. Restore to re-enable.
Unknown choices retain native appearance. The API helper alone does not
persist selection or set Bootstrap mode. Verify tab focus, grid and dialog
behavior, initial paint, mobile, RTL, chart legibility and keyboard access.

Before upgrading from 0.2.5 to 0.2.6 or reverting, require a matching prior
receipt and unchanged managed hashes. Check the Logistics copper to teal
accent change and fixture continuity. Hold on drift. Restore a missing
stylesheet only after scoped approval. Recover interrupted work only against
a trusted journal and matching before/staged hashes. Remove only intact
insertions, the owned stylesheet and matching metadata. Keep unrelated files
and preferences. Recompare the control, reinstall and repeat on a fresh host.

## Consumer hold

Require a separate verification and staging decision before integration.
Use a fresh pinned derivative and IMPORT-PROMPT.md, including host facts and
the normal resolver. A refusal ends integration. No overrides. Independent
consumers must review licensing (especially the stock demo map), validate
their own project markers and complete TK-01–12 with an approved importer.
This work does not grant any consumer release authority.
