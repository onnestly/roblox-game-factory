# Run artifacts, state and release evidence

Use one directory per game, with no secrets. Paths below are relative to `runs/<run_id>/`.

| Artifact | Required content |
|---|---|
| state.json | run_id, phase, template_id, source_revision, source_sha256, owner, universe_id, place_id, build_revision, build_sha256, artifact paths, blockers, timestamps |
| brief.json | user theme, selected scope, questions/answers, references, delegated decisions, trend evidence |
| analysis.json | observed loop, source structure, original scripts and object paths, baseline evidence, defects, dependencies |
| rights.json | source and asset permission evidence, limits, attribution, commercial and redistribution status |
| design.json | scope matrix, theme art direction, preserved and changed systems, implementation plan |
| assets.json | each asset source, ID, license, author, role, compatibility, audit, object path |
| security.json | findings, severity, evidence, mitigation, remaining risks |
| monetization.json | SKU, product type, entitlement, proposed price, actual IDs, receipt tests |
| qa.json | test cases, status, expected/observed results, evidence, version |
| marketing/manifest.json | V1–V5 paths, dimensions, hashes, composition records, review, icon |
| changes.md | meaningful implementation changes, fixes and limitations |
| user-feedback.jsonl | user feedback and target build revision |
| approval.json | exact tested build fingerprint, user playtest confirmation, explicit publication permission, target, selected marketing |
| release.json | target IDs, request/response evidence, version, visibility, URL, rollback checkpoint |
| events.jsonl | append-only phase and action log; no secrets |

## State machine

`BRIEF → SOURCE_VERIFIED → AUDITED → BASELINE_TESTED → DESIGNED → BUILT → QA_PASSED → PRIVATE_STAGED (optional) → USER_PLAYTEST → RELEASE_APPROVED → RELEASED`.

`REVISION_REQUIRED` returns to BUILT/QA; `BLOCKED` records a resumable prerequisite; `FAILED` records an unrecoverable run and evidence. Monetization and marketing are parallel tracked deliverables, not implicit state changes. A phase is earned by artifacts, not by a claim in a chat message. Maintain atomic state writes. Never reuse approval after material edits. Record each batch run independently.

## Approval record

Example structure (placeholders, not actual permission):

```json
{
  "run_id": "example-run",
  "build_revision": "example-revision",
  "build_sha256": null,
  "staged_place_version": null,
  "user_playtest_confirmed": false,
  "explicit_public_release_approved": false,
  "approved_at_utc": null,
  "approval_message": null,
  "owner_id": null,
  "universe_id": null,
  "place_id": null,
  "selected_thumbnail": null,
  "selected_thumbnail_sha256": null,
  "icon_sha256": null
}
```

Populate only from actual evidence. Never set an approval boolean on behalf of the user. An approved hash must be the current tested artifact. Any changed build, monetization entitlement, or material marketing changes require a new review. A failed publishing attempt requires readback before retrying. Keep previous private versions for rollback; do not automatically overwrite a live unrelated place.
