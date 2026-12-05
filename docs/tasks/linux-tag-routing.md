# Linux checks and tag-only release routing

Run CI and conformance directly on pushes to main. Preserve the existing PR
paths and reuse both jobs from the version-tag workflow. Keep the exact tag,
live commit, environment and dependency-order checks. No release is part of
this change.

Refresh only the yanked pin-project-lite lock entry. Check the staged tree
with workflow linting, secret scanning and the pre-push gate. Verify main
starts CI and conformance without a release run. A rollback must restore
both main check triggers together with the previous release trigger to
avoid duplicate or missing checks. Keep the non-yanked lock entry.
