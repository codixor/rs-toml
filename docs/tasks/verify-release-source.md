# Verify the source of release tags

Level: L3

Goal: Allow publication only from the exact Cargo version tag on a commit reachable from main.

Acceptance criteria:
- Reject branch events, mismatches, moved or deleted tags and unmerged commits.
- Accept annotated and lightweight tags on current and older main commits.
- Repeat verification after environment approval and before each public write.

Out of scope: crate code, versions, dependency order and release credentials.

Likely files: release and CI workflows, scripts/verify_release.py and its tests.

Risks: stale refs on retries, shallow history and workspace version inheritance.

## Plan

Use a fresh fetch of both refs and check the event, checkout, peeled tag and ancestry.
Exercise the checks in disposable Git repositories on Linux CI. Keep both package
uploads and GitHub release creation behind the same verification.

## Progress

The existing workflow checks the remote tag once and lacks a main ancestry check.
The cratesio environment now permits only version tags. See the PR for gate evidence.

## Decisions

Accept ancestors so a reviewed release can finish after main advances.
Keep checks independent of credentials and registry availability.
