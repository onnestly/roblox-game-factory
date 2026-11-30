<p align="center">
  <img src="docs/media/blueprint.gif" alt="Roblox Game Factory" width="640">
</p>

An agent skill for building themed Roblox games from an existing library of place files. It handles template selection, reskinning, asset reuse, monetization, marketing and testing in Roblox Studio.

[Skill](SKILL.md) · [Game catalog](docs/CATALOG.md) · [Thumbnail guide](references/thumbnail-guide.md) · [Configuration](config.json)


## Quick start

You need Roblox Studio, an agent that supports local skills (such as Codex or Claude Code), and Python 3.10+ for the library tools. Git is needed to fetch upstream repositories.

1. Extract the full package and make the `roblox-game-factory` directory available to your agent. Follow your client's instructions for installing local skills.
2. Enable the [Roblox Studio MCP server](https://create.roblox.com/docs/studio/mcp) and connect it to your agent.
3. Review [`config.json`](config.json). Spending and public release are disabled by default.
4. Check the local library:

   ```bash
   python scripts/check_package.py
   python scripts/sync_library.py --initial --list
   ```

5. Ask your agent to use the skill:

   ```text
   Use roblox-game-factory: build.
   ```

The agent offers ten current theme ideas, or accepts your own. It asks up to three creative questions, requests optional references, and lets you choose LIGHT or FULL. If you already know the theme, skip those steps:

```text
Use roblox-game-factory: build --theme "cat-eared fantasy characters" --mode light.
```

A compatible agent and connected Studio tools are required. The skill is not a standalone game generator.

## Game library

The initial registry contains **64 game entries**, including 25 unique local place files in the full v7 package. Ten additional candidates are listed separately. The library also contains four asset packs and 20 thumbnail references.

<p align="center">
  <img src="docs/media/catalog-scroll.gif" alt="Scrolling catalog of 74 registered game templates; LOCAL and INDEXED indicate availability" width="640">
</p>

[Full game catalog](docs/CATALOG.md) · [CSV](library/catalog.csv) · [JSON registry](library/templates.json)

| Game | Genre hint | Source |
| --- | --- | --- |
| +1 Speed ASMR Keyboard Chocolate | Incremental / speed | Local |
| +1 Speed Monkey Escape | Incremental / escape | Local |
| Power Training Simulator | Training / incremental | Local |
| Muscle Training Simulator | Training / incremental | Local |
| Clicker Kingdom | Clicker | Local |
| Oldest T Tower Defense | Defense | Local |
| Slime RNG Modded | RNG | Local |
| Kick A Lucky Block | RNG | Local |
| Farm Tycoon | Tycoon | Local |
| Swing Obby For Brainrots | Obby | Local |
| Noob Defense | Defense | Upstream |
| Clickity Click | Clicker | Upstream |
| Robbing Simulator | Simulator | Upstream |

Genre labels are provisional. Local files have been checked against their manifests, but their gameplay, security and reuse rights still require review. `TrainingSimulator` is a byte-identical alias of `Muscle Training Simulator`, not an additional original.

<details>
<summary>Upstream sources and library imports</summary>

The initial collection includes entries from [JonahPWR / Open Source Roblox Games](https://github.com/JonahPWR/Open-Source-Roblox-Games) and [GamerKreep / Mass Uncopylocked](https://devforum.roblox.com/t/mass-uncopylocked-35-free-games-and-projects/2880269), alongside the user-supplied files. There are 39 registered external entries after provisional title matching. Their binaries are not bundled; binary duplication has not been established.

Fetch the registered GitHub originals on an internet-enabled machine:

```bash
python scripts/sync_library.py --initial
```

For authorized collections downloaded manually:

```bash
python scripts/import_collection.py --source jonahpwr --input games.zip --dry-run
python scripts/import_collection.py --source jonahpwr --input games.zip
python scripts/import_collection.py --source gamerkreep --input /path/to/forum-files
python scripts/render_catalog.py
```

Forum files may require a permitted Studio save or manual download. Never bypass copy protection. Unmatched filenames and conflicting versions are reported instead of guessed. Imports preserve source provenance and record SHA-256; a registry entry is not a substitute for an actual place file.

</details>

### Asset packs

| Pack | Contents (provisional) |
| --- | --- |
| Combinethese2 | Reusable models |
| skateboards | Skateboard models |
| Realistic Desert Assets | Desert environment |
| assets | General asset collection |

The agent searches the [local asset registry](library/assets.json) and Roblox Creator Store/Marketplace first. Licensed free external models can be used when they fit better. Custom modeling is reserved for simple geometry, missing assets or explicit requests.

## Reskin modes

| | LIGHT | FULL |
| --- | --- | --- |
| Characters, key models and visible text | Retheme | Retheme |
| UI | Essential changes | Complete redesign |
| Map, scenery, lighting and effects | As needed | Thematic treatment |
| Gameplay | Preserve and repair | Preserve and repair |
| Monetization, marketing and QA | Included | Included |

Both modes reuse the actual mechanics of the chosen source. The agent inspects the game before deciding what to change.

## Thumbnails

Each game gets five original 16:9 thumbnails and a square icon. The local reference pool contains 20 supplied examples. Additional compositions come from the [Frrazers dataset](https://tools.frrazers.com/dataset/).

| Variant | Treatment |
| --- | --- |
| 1 | Adapt a local reference composition to the new game. |
| 2 | Fully restyle that composition, including the environment. |
| 3 | Full adaptation of a distinct dataset composition. |
| 4 | Full adaptation of a second distinct dataset composition. |
| 5 | Full adaptation of a third distinct dataset composition. |

<p align="center">
  <img src="docs/media/composition-reel.gif" alt="Examples of thumbnail compositions from the local reference collection" width="640">
</p>

The animation shows existing reference artwork for composition study, not generated outputs or playable game previews. The actual layouts for V3–V5 are chosen from the dataset for each game.

The dataset is not bundled. Download and extract its thumbnails locally, then build an index:

```bash
python scripts/index_thumbnails.py --root library/thumbnail_dataset --output library/thumbnail_dataset_index.jsonl
```

See the [thumbnail guide](references/thumbnail-guide.md) and [dataset setup](references/dataset.md). References are for composition analysis, not direct reuse as game artwork. Thumbnail claims must match the playable game.

## Testing and release

After implementation and QA, the agent provides a local or authorized private test build, test evidence, five thumbnails and an icon. The user plays the game and sends feedback. Fixes are tested again. Only explicit approval of the exact tested revision allows public release, subject to permissions and other release gates. This also applies to batch runs.

See [run state and approvals](references/run-state.md) for the full review process.

## Repository layout

```text
SKILL.md              Agent instructions
config.json           Permissions and defaults
library/              Registries, originals and asset packs
references/           Runbooks and thumbnail examples
docs/CATALOG.md       Complete game catalog
scripts/              Import, validation and indexing tools
tests/                Offline helper tests
runs/                 Per-game workspaces (created locally)
```

| Documentation | |
| --- | --- |
| [SKILL.md](SKILL.md) | Complete agent instructions |
| [Engineering and QA](references/workflow.md) | Implementation and testing |
| [Genre adapters](references/genre-adapters.md) | Genre-specific checks |
| [Thumbnail guide](references/thumbnail-guide.md) | Five-variant specification |
| [Dataset setup](references/dataset.md) | External reference pool |
| [Run state](references/run-state.md) | Checkpoints and approval |
| [Roblox documentation](references/roblox-docs.md) | Platform references |

To regenerate the catalog or run the helper tests:

```bash
python scripts/render_catalog.py
python -m unittest discover -s tests -v
```

## Status and rights

The full local package includes the original user-supplied files; a GitHub checkout may only contain metadata. The upstream binaries and external thumbnail dataset have not been downloaded. Offline checks are not Studio playtests or commercial clearance. Real production requires an authorized Studio session, reviewed sources and applicable permissions.

The default `.gitignore` excludes private originals, third-party reference images, dataset files, credentials and run artifacts. Only redistribute content when its terms allow it; retain required notices. No blanket license is applied to third-party content.
