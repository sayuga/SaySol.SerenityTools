# Disposable sandbox architecture

The primary development target is exact Serene 10.24.0. Generate each fresh
control with sandbox/scripts/stock-control.sh. The retained sandbox/host and
manifest.yaml refer to the historical 10.5.2 scaffold. The following tag
rules apply to future promotion, independently of development selection.

The approved baseline is an immutable Git tag. A working instance is a copy
created by the bounded instantiate script; capsule installers mutate only that
copy. Evidence is preserved outside it before disposal.

Promotion requires dependency update, regeneration review, clean validation,
regression of verified capsules, review, and explicit owner approval. Only then
may an owner create sandbox/v-baseline-serenity-version and set the manifest to
approved. CI never advances pins or creates approval tags.

Capsule evidence is invalid unless the same fresh host first recorded a clean
baseline PASS.
