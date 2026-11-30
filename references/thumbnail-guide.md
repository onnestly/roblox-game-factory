# Five-thumbnail production specification

## Deliverables

Produce five separate horizontal 16:9 thumbnails and one distinct square icon for each completed game, independent of LIGHT/FULL scope. Default filenames `thumbnail-v1.png` through `thumbnail-v5.png`, `icon.png`. Follow current Roblox upload constraints; 1920×1080 is a production target, not a claim about a minimum size. Do not generate any images when the user merely edits the skill.

## Reference pools

- Local: the twenty user-provided reference images indexed in `thumbnail_examples/index.json`. Check the file exists and visually inspect it. V1 and V2 default to this pool.
- External: Frrazers Icons & Thumbnail Dataset. V3, V4 and V5 default to this pool. Follow `dataset.md`. These are reference images, not art assets to publish or trace.
- User-specified references: accept overrides and record them. Do not copy protected character designs, logos, distinctive art or exact compositions.

## Visual direction

Build thumbnails from a real game content sheet: main character(s), actual props and mechanics, real progression and rewards, target audience, colors, screenshots, and confirmed text claims. Select a story the viewer can understand in one second. A readable focal point and clear action beat matter more than maximal glow. Use saturated Roblox-style environments if appropriate, strong silhouette contrast, generous negative space, readable short typography and deliberate expressions. For cute themes, use coherent playful shapes and palette rather than indiscriminate pink. Do not automatically add arrows, rainbow text or levels if the game has no comparison mechanic. No fake discounts, bonuses, jackpots, rarity, events or counts. No misleading representations of unavailable content.

## Composition vocabulary

| Family | Story | Suitable only when |
| --- | --- | --- |
| Progression comparison | Small start → powerful end state | Verified upgrade/evolution path |
| Scale contrast | Player beside huge object | Real scale mechanic or giant NPC |
| Action freeze | Player performing core action | Action exists and is recognizable |
| Horde pressure | Defender surrounded by enemies | Actual wave or survival loop |
| Rarity reveal | Hero discovers collectible | Actual obtainable collection |
| Route/challenge | Visible obstacle course and goal | Actual navigation/obby |
| Transformation | Before/after of item or character | Actual transform/merge mechanic |
| Hero close-up | Strong distinctive mascot or prop | Mascot/object is actually in game |
| World showcase | Establishing shot of themed environment | Environment exists or faithful stylization |
| Resource spectacle | Harvest, factory or collection in motion | Actual resource loop |
| Rivalry | Two players/teams compete | Actual competitive mode |
| Rescue | Player helps endangered character | Actual rescue objective |

## Variant briefs

### V1 — Local composition adaptation

- Choose a local reference with a relevant story.
- Abstract the arrangement and focal hierarchy, not the exact artwork.
- Replace characters, objects, inscriptions and branding with the new game content.
- Keep generic Roblox-like scenery if it fits.
- Use original rendering and verify claims.

### V2 — Local composition, full theme

- Retain V1's composition family and main narrative.
- Fully redesign scenery, sky, terrain, material, decorations, lighting, typography and effects around the theme.
- Maintain a visually coherent game identity.
- V2 should clearly differ from V1, but still read as the same high-level story.

### V3 — External composition A

- Inspect and select one dataset reference with a new composition family or fundamentally different visual narrative from V1/V2.
- Rebuild using original game-accurate characters and props.
- Fully theme the setting and graphic design.

### V4 — External composition B

- Use a separate dataset reference.
- Change narrative hook, focal subject and spatial arrangement from V1–V3.
- Fully adapt to the selected theme.
- Example: where V3 is a close-up action scene, V4 could show a route, discovery, or environmental challenge if supported.

### V5 — External composition C

- Use another dataset reference, distinct from all previously selected concepts.
- Fully adapt the visual world, objects, and typography.
- Aim for a different emotional hook (spectacle, tension, accomplishment, discovery, humor) consistent with actual gameplay.

V1 and V2 intentionally share one composition family; V3–V5 should form three additional distinct families. If the game cannot truthfully support four completely different families, document the constraint and distinguish the three alternatives by meaningful narrative and framing rather than fabricating mechanics. When the external pool is unavailable, use a recorded fallback, not invented dataset provenance.

## Generator brief template

For each candidate record: `variant`, `reference_pool`, `reference_id`, `reference_observation`, `composition_family`, `story`, `focal_subject`, `camera`, `foreground`, `midground`, `background`, `lighting`, `palette`, `actual_game_objects`, `allowed_text`, `forbidden_claims`, `output_ratio`, and `review_notes`.

Pass actual avatar images or screenshots if available. Ask the generator for an original scene, not pixel-perfect copying. Prefer native text generation only if readable; use permitted graphics tools to correct typography if needed. If no image generation is available, use original staged Studio shots and approved graphics tools. If neither is available, mark marketing blocked and hand off only actual artifacts; do not fake a completed set.

## Review rubric (0–2 each)

- Truthfulness: all gameplay and text claims match actual build.
- Theme fit: appropriate characters, mood, world.
- Composition: focal hierarchy, clear one-second story.
- Legibility: readable at small thumbnail sizes; no clipped or misspelled text.
- Differentiation: distinct concept relative to required variants.
- Originality: no copied branding, art, or protected characters.
- Technical quality: correct aspect ratio, clean output, no unwanted artifacts.

Truthfulness and originality must pass independently; a high total never compensates for a failure. Review all five as a set; fix visually redundant variants. Verify actual PNG files, dimensions and hashes. The square icon should emphasize a recognizable character/object or simple mark, not a cropped crowded thumbnail. Deliver the five images and icon for user selection before release.
