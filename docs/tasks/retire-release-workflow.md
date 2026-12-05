# Retire the historical release workflow

Level: L3

Goal: Prevent old tag pushes and reruns from using earlier release logic.

Acceptance criteria:
- Give verified publication a new workflow path and GitHub ID.
- Disable the former release workflow by ID and keep it disabled.
- Preserve all checks, package order, tag restrictions and release history.

Out of scope: crate code, versions, credentials and existing tags.

Likely files: the release workflow and this task record.

Risks: reusing the old path or enabling the old ID restores historical workflows.

## Plan

Move the checked workflow to verified-release.yml and disable release.yml in GitHub.
Reserve the old path with an inert, unprivileged placeholder to retain its disabled ID.
Compare the workflow semantics, lint it and run the repository gate. After merge,
check both IDs, the deployment policy and CI on main. Do not publish a test version.

## Progress

A credential-free probe in rs-ocr confirmed GitHub refused a disabled workflow
rerun and ignored another tag on its historical commit. See the PR for gate evidence.

## Decisions

Keep old runs for audit. Future changes must retain the new path and leave the
former ID disabled. Roll back a faulty release by fixing the verified workflow.
