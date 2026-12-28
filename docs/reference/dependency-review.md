# Dependency review for Serene 10.24.0

Follow the [integration policy](../DEVELOPMENT.md#open-source-first-integration-policy)
before copying, installing or publishing any component. Record the purpose,
origin and immutable version, license and notices, distribution model,
security results and ongoing maintenance owner. Recheck when a version,
license or delivery model changes. Include static and native assets.

## Stock control findings

- The official [Serenity source](https://github.com/serenity-is/Serenity/tree/0c0a6c2da50596f35f6157c16ea5dd8ef9007c13)
  is MIT. Serene registers its own SkiaSharpImageProcessor. The NuGet lock
  contains SkiaSharp 4.159.0 and its native assets with MIT declarations.
  Review native notices before redistribution. SixLabors.Fonts 1.0.0 declares
  Apache-2.0. ImageSharp is absent. No ImageSharp credential is needed here.
- ThemeKits is MIT, has no runtime package dependencies and adds no remote
  assets. TypeScript 5.9.3 is an Apache-2.0 build dependency. No paid asset,
  paid service or subscription was added.
- The template's DashboardIndex.cshtml uses the demo world map. The installed
  jvectormap-next 3.2.0 package declares AGPL or commercial terms and includes
  the GNU AGPL v3 text. jvectormap-content 0.2.0 separately declares MIT.
  The data license does not license the renderer. A clean security audit
  cannot establish permission to distribute the map.

## Consumer decision

Preserve the upstream map in the isolated stock control. In a separate,
authorized product project, omit the demo when it serves no requirement.
If geographic summaries are needed, first consider Serenity's existing
grid or chart capabilities. If those do not fit, build a small accessible
summary in-house using owned data. Verify that any removed dependency is
unused, rebuild from its updated lock and check emitted bundles and notices.
If the renderer must stay, review the applicable AGPL obligations for that
deployment before distribution. Paying for a commercial license is a last
resort requiring separate explicit approval.

The evidence packet includes license declarations, including license-file
references and entries marked for review. Those are follow-up items for
distribution review. No commercial application, agreement or account was
changed by this assessment.
