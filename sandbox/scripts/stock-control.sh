#!/usr/bin/env bash
# Create an empty, isolated official Serene control. Never launch the web app.
set -euo pipefail
umask 077
repo="$(cd "$(dirname "$0")/../.." && pwd)"
target="${1:-}"
[[ "$target" == /* && ! -e "$target" && ! -L "$target" ]] || {
    echo "Supply a new absolute path outside the repository" >&2
    exit 2
}
target="$(realpath -m "$target")"
[[ "$target/" != "$repo/"* ]] || exit 2
mkdir "$target"
mkdir "$target/evidence"
exec > >(tee "$target/evidence/build.log") 2>&1
export DOTNET_CLI_HOME="$target/cli" DOTNET_CLI_TELEMETRY_OPTOUT=1
cd "$target"
echo "SaySol disposable sandbox instance" > .saysol-sandbox-instance
date -u
"$repo/sandbox/scripts/preflight.sh"
[[ "$(dotnet --version)" == 10.0.405 ]]
package=Serene.Templates.10.24.0.nupkg
curl --fail --silent --show-error --location --retry 2 \
    https://api.nuget.org/v3-flatcontainer/serene.templates/10.24.0/serene.templates.10.24.0.nupkg -o "$package"
echo "48d940189a1aeea728a86301c0344771b54f5b1fa06016fa417d67c074d5b979  $package" | sha256sum --check
dotnet new install "./$package"
dotnet new serene -n Proof -o host
find host -type f -print0 | sort -z | xargs -0 sha256sum > evidence/stock.sha256
cd host/Proof.Web
echo 'efd8b1db24b41ab0a9003306e2ad41e551ef06da7205d1b733eec505c5ee626a  package-lock.json' | sha256sum --check
cp "$repo/sandbox/serene-10.24.0.lock.json" packages.lock.json
npm ci --ignore-scripts --no-audit
npm audit
dotnet tool restore
dotnet restore --locked-mode -p:NuGetAuditMode=all '-p:WarningsAsErrors=NU1900%3BNU1901%3BNU1902%3BNU1903%3BNU1904'
dotnet build -c Release --no-restore
echo 'Stock build complete. Sign-in, dashboard, CRUD and restart checks still required.'
