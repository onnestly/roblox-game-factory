# Engineering and QA runbook

## Working copy discipline

Read `SKILL.md` first. Use a read-only original and a working copy. Verify target Studio instance and current place before editing; capture initial hash and save checkpoints before destructive changes. Read official tool schemas and current platform docs. Do not use arbitrary binary editing. Keep network and live data services disabled for untrusted baseline inspection. Do not run downloaded code or unknown plugins.

## Review sequence

1. Inspect game tree and all nested scripts; build dependency inventory.
2. Review remote module loads, network requests, credentials, admin functions, teleport destinations, purchase IDs and data stores.
3. Remove or replace unsafe dependencies only after identifying necessary behavior.
4. Confirm code and asset use permissions. Record required notices and limitations.
5. Execute baseline tests in an isolated copy only after audit.
6. Capture evidence and actual mechanics, then design LIGHT/FULL changes.
7. Apply reversible patches and run focused tests.
8. Re-test full gameplay and inspect logs before handoff.

## Test matrix

Status values: NOT_RUN, PASS, FAIL, BLOCKED, NOT_APPLICABLE. A PASS requires an observed result. A NOT_APPLICABLE requires an explanation.

| ID | Test | Expected evidence |
|---|---|---|
| QA-01 | Original fingerprint | Registered SHA-256 matches actual bytes |
| QA-02 | Working copy | Save/reopen without changing original |
| QA-03 | Static script review | Findings and mitigation for all reachable dependencies |
| QA-04 | Startup | No fatal errors blocking play |
| QA-05 | Spawn | Correct location, rig, camera, input |
| QA-06 | Onboarding | New player can identify and perform first action |
| QA-07 | First reward | Server grants intended reward once |
| QA-08 | Repeat loop | Several successful cycles; no stalled progression |
| QA-09 | Invalid client input | No unauthorized grant on malformed requests |
| QA-10 | Repeated remotes | Rate limit or validation prevents abuse |
| QA-11 | Numeric boundaries | No negative, NaN, infinite or overflow state |
| QA-12 | Upgrade | Correct cost, effect and failure when insufficient funds |
| QA-13 | Respawn/restart | Clean reset and correct persistent state |
| QA-14 | Load/save | Isolated test data round trip |
| QA-15 | Data failure | Existing data not overwritten by fallback defaults |
| QA-16 | Disconnect | Cleanup and durable rewards as designed |
| QA-17 | Multiplayer | Relevant game rules function across clients |
| QA-18 | Asset permissions | Required assets load for target audience |
| QA-19 | NPC compatibility | Rig, hitbox, animations and path/AI work |
| QA-20 | Map collisions | No unintended blockers, falls or stuck spawn |
| QA-21 | Desktop UI | Text, buttons, layout and controls work |
| QA-22 | Mobile UI | Touch, safe areas, scaling and text readable |
| QA-23 | Performance | Representative workload, evidence of bottlenecks |
| QA-24 | Pass entitlement | Correct ownership check; no duplicate grant |
| QA-25 | Product receipt | Idempotent grant, retries, unknown IDs handled |
| QA-26 | Payment refusal | No grant after cancellation; no aggressive re-prompt |
| QA-27 | Product target | IDs belong to correct experience, no inherited IDs |
| QA-28 | Branding | Old unrelated branding removed; notices preserved |
| QA-29 | Marketing | Five images and icon exist; truth and distinction checked |
| QA-30 | Rights | Commercial permission/attribution evidence complete |
| QA-31 | Build delivery | Tested exact version can be opened or played privately |
| QA-32 | Revision regression | All impacted areas re-tested after feedback |
| QA-33 | Release approval | User approval matches version and selected assets |
| QA-34 | Public readback | Correct target, version, visibility and link confirmed |

Expand relevant tests using `genre-adapters.md`. Save expected outcome, observed outcome, environment, commands, console logs and screenshots where helpful. Do not claim device performance without a representative measurement. Critical gameplay, security, rights and commerce failures block release. Disclose noncritical limitations and require acceptance where relevant.

## Marketplace and release operations

Before a write, verify owner, universe, place and current version. Use documented APIs or authorized UI. Keep product SKUs stable and reconcile before retries. Never spend Robux without permission. Local/mock tests and live payment tests are separate. Use a private staging destination only if permitted; never accidentally expose a public game during test. Upload the exact approved build, set selected original marketing assets, read back state, and record a rollback version. The user must playtest and approve the current revision before public publication.
