# Genre-specific reskin adapters

Select based on inspected gameplay, not filenames. Each adapter is a preservation checklist, not proof the template has these features. Do not implement irrelevant features merely because they appear below.

## Incremental, speed and training

Preserve actual gain triggers, server-side stat update, upgrade/rebirth logic, unlock conditions, save schema (isolated namespace) and movement constraints. Theme training objects, gain labels, tiers, trails and zones. Test spawn at starting values; repeated gains; upgrade cost; insufficient funds; max numeric ranges; movement at large stats; finish and reset; rejoin. If speed increases, test camera and physics at high speed. Do not promise `+1 per second` unless that is the real trigger.

## Clicker and idle

Preserve authoritative click rewards, rate limits, passive income scheduler, purchase/upgrade state and persistence. Theme the click target and upgrades. Test click spam, simultaneous requests, zero and large values, passive income when intended, rejoin and timer cleanup. Never implement an untested client-only economy.

## Defense, wave survival and tower defense

Identify actual objective, attacker/defender roles, routes, wave generator, targeting, health, damage and rewards. Preserve target references and NPC rig behavior. Theme NPCs, objective, units and optional environment. Test first and later waves, objective damage, victory/defeat, restart, targeting, path clearance, multiple players, cleanup and rewards. If towers do not exist, do not introduce them in the marketing. If NPC skins are swapped, confirm hitboxes, animation and movement.

## Merge and evolution

Preserve valid merge pairs, occupancy, spawn scheduling, tier ordering, inventory and authoritative rewards. Theme a coherent sequence of objects; visibly differentiate levels. Test invalid pairs, full board, simultaneous drag/merge, max tier, rejoin, save and reset. Do not falsely depict infinite tiers if capped.

## Tycoon and farming

Preserve plot ownership, purchase dependencies, production/harvest triggers, income, storage and reset. Theme produced objects and plot decoration. Test claim/release, cross-player ownership, locked purchases, income, upgrades, harvest, rejoin and cleanup. Avoid inherited external monetization IDs.

## RNG, pets and collection

Preserve server-side weighted selection, inventory, equip/unequip, collection indexing, duplicates and storage. Use original permitted collectible models with recognizable silhouettes. Test weight totals and edge cases, duplicate grants, inventory caps, client manipulation, equip limits and rejoin. Paid random items disabled by default; don't use unverified displayed probabilities or fake rarity. Distinguish collection from stealing mechanics; if theft exists, test protections, ownership transfer and conflict rules.

## Obby, escape and traversal

Preserve spawn/checkpoint/finish/reset and actual movement mechanics. Theme course, props and hazards without blocking valid paths. Test every checkpoint, death, fall reset, restart, skip attempts and finish rewards. Confirm mobile controls and camera. If vehicle traversal exists, test mount/dismount, collision, stability and reset.

## Arena, sports and PvP

Preserve round flow, teams, rules, hit validation, scoring and respawn. Theme arena and permitted characters/equipment. Test multiple clients, disconnects, score, team balance, cooldowns and server validation. Keep fictional non-harassment objectives. Do not claim matchmaking or competitive ranking unless present.

## Roleplay, horror and showcase

Inspect whether the project is actually a game or an environment demo. Preserve functional interactions, doors, tasks, objective and navigation. Theme atmosphere and props within audience requirements. Test interaction ownership, spawn, reset and completion if present. A showcase alone is not a full playable game; don't market it as one.
