# Require relevant fuzz checks

Keep one required GitHub Actions result named `Required fuzz result` on every
pull request. Compare the PR head with its merge base. Changes to parser
sources, the root manifest, fuzz inputs or the gate itself must pass all four Linux fuzz targets.
Unrelated changes can skip the matrix. Scheduled and manual runs keep all
targets. A failed comparison, cancellation or missing result must block merging.

Test path selection, deleted files, unrelated base changes and the result
table. Run the pre-push gate, then verify the real matrix on the workflow PR.
Add the required context only once GitHub reports it. If reverting the workflow,
remove that context from the live main ruleset first to avoid a pending check.
Keep the other required jobs and administrator-only version tags in place.
