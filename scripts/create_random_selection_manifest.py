#!/usr/bin/env python3
\"\"\"Create a reproducible random sparse-view manifest from a frozen template.

The template supplies the frozen full-scene COLMAP provenance, candidate pool,
and held-out test images.  Only ``train_images`` and selection metadata change.
\"\"\"

import argparse
import hashlib
import json
import random
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", type=Path, required=True,
                        help="Existing manifest for the same scene and budget.")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, required=True,
                        help="Selector seed; this does not change model training seed.")
    args = parser.parse_args()

    manifest = json.loads(args.template.read_text(encoding="utf-8"))
    eligible = list(manifest["eligible_train_images"])
    count = int(manifest["selected_view_count"])
    if not 0 <= args.seed:
        raise ValueError("seed must be non-negative")
    if count > len(eligible):
        raise ValueError("template requests more views than eligible candidates")

    # Sample from the canonical manifest order, then sort filenames for stable
    # downstream reading.  Randomness is entirely determined by selector_seed.
    selected = sorted(random.Random(args.seed).sample(eligible, count))
    manifest["selector"] = "random"
    manifest["train_images"] = selected
    manifest["train_names"] = selected
    manifest["selection"] = {
        "strategy": "random_without_replacement",
        "training_view_count": count,
        "eligible_training_view_count": len(eligible),
        "selector_seed": args.seed,
        "template_manifest": str(args.template),
        "template_manifest_sha256": sha256(args.template),
        "note": "The selector seed chooses the subset; model training seed is fixed separately by the launcher.",
    }
    manifest["summary"] = {
        "eligible_training_view_count": len(eligible),
        "selected_training_view_count": count,
        "held_out_test_view_count": len(manifest["test_images"]),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {count} train / {len(manifest['test_images'])} test; selector seed {args.seed}")


if __name__ == "__main__":
    main()
