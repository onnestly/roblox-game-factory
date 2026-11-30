# External thumbnail composition library

Source: https://tools.frrazers.com/dataset/ (listing checked 2026-11-30).
The publisher describes a March–April 2026 scrape of public Roblox pages: 100,750 thumbnails (768×432 WebP, 5.71 GB), 43,115 icons (256×256 WebP, 783 MB), 28,756 games. The combined download is advertised as 6.49 GB. The artwork remains the property of its original creators. Treat it as private reference material, not licensed game art or evidence of current trends. The dataset files are NOT bundled in this repository.

## One-time setup

1. Open the source page and use its actual **Thumbnails only** download. Do not invent direct download endpoints.
2. Verify sufficient free space (archive plus extracted files plus headroom). Do not start a large download if the configured budget or user environment does not permit it.
3. Extract the archive safely into `library/thumbnail_dataset/`, or another user-approved local directory outside Git.
4. Index it: `python scripts/index_thumbnails.py --root library/thumbnail_dataset --output library/thumbnail_dataset_index.jsonl`.
5. Store the index path in the run configuration. It is local and ignored by Git.
6. If only a subset is available, index the real subset; do not pretend that all 100,750 thumbnails were retrieved.

## Finding visual references

File format reported by publisher: `universeId_YYYYMMDD_HHMMSS[_n].webp`. The index records actual paths and parsed fields, not fabricated tags. Use a confirmed universe ID from observed relevant games when possible: `python scripts/index_thumbnails.py --root library/thumbnail_dataset --sample 24 --universe 123456` (replace the illustrative ID). Without an ID, sample a bounded set across games, inspect contact sheets or actual images using available vision tools, then narrow by composition. The helper is an inventory sampler, NOT semantic image search. An optional local image embedding or vision classification pipeline may enrich tags if installed, with evidence of actual visual inspection; do not invent tags from filenames.

Search in batches of 24–60 images. Prefer relevant gameplay families and a variety of focal arrangements. Keep selected candidates in a run-local reference ledger containing filename, universe ID if parsed, source page, actual inspected visual description and composition family. Use independent reference images for V3, V4, V5 when available; select distinct stories, not only different poses. Never redistribute the full scrape or upload original scraped art as game thumbnails.

If the dataset cannot be downloaded or browsed, record the error and use distinct local reference compositions or actual staged gameplay scenes. The five-variant requirement remains. No invented filenames, URLs, source IDs, or claims that the images were visually inspected.
