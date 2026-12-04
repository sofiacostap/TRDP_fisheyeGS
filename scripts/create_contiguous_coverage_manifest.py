#!/usr/bin/env python3
"""Create a reproducible contiguous-coverage sparse-view manifest.

Camera centres are projected onto the first two PCA axes of the frozen COLMAP
reconstruction.  The selected views are uniformly distributed *within one
contiguous angular sector*, while the permanent test split remains unchanged.
"""

import argparse
import hashlib
import json
import math
import struct
from datetime import datetime, timezone
from pathlib import Path

import numpy as np


def read_next(fid, size, pattern):
    return struct.unpack("<" + pattern, fid.read(size))


def read_colmap_poses(images_bin: Path):
    poses = {}
    with images_bin.open("rb") as fid:
        for _ in range(read_next(fid, 8, "Q")[0]):
            data = read_next(fid, 64, "idddddddi")
            qvec = np.asarray(data[1:5], dtype=np.float64)
            tvec = np.asarray(data[5:8], dtype=np.float64)
            name_bytes = bytearray()
            while (char := fid.read(1)) != b"\x00":
                name_bytes.extend(char)
            image_name = name_bytes.decode("utf-8")
            count = read_next(fid, 8, "Q")[0]
            fid.seek(24 * count, 1)
            poses[image_name] = (qvec, tvec)
    return poses


def qvec_to_rotation(qvec):
    q0, q1, q2, q3 = qvec
    return np.array([
        [1 - 2 * (q2 * q2 + q3 * q3), 2 * (q1 * q2 - q0 * q3), 2 * (q1 * q3 + q0 * q2)],
        [2 * (q1 * q2 + q0 * q3), 1 - 2 * (q1 * q1 + q3 * q3), 2 * (q2 * q3 - q0 * q1)],
        [2 * (q1 * q3 - q0 * q2), 2 * (q2 * q3 + q0 * q1), 1 - 2 * (q1 * q1 + q2 * q2)],
    ])


def signed_circular_difference(angle, centre):
    """Return angle-centre wrapped to [-pi, pi)."""
    return (angle - centre + math.pi) % (2 * math.pi) - math.pi


def sha256(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-manifest", type=Path, required=True)
    parser.add_argument("--images-bin", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--coverage-degrees", type=float, required=True)
    parser.add_argument("--centre-degrees", type=float, default=0.0)
    args = parser.parse_args()

    if not 0 < args.coverage_degrees <= 360:
        raise ValueError("coverage must be in (0, 360]")
    baseline = json.loads(args.baseline_manifest.read_text(encoding="utf-8"))
    eligible = list(baseline["train_images"])
    if not 1 < args.count <= len(eligible):
        raise ValueError("count must be between 2 and the number of eligible training images")

    poses = read_colmap_poses(args.images_bin)
    missing = sorted(set(eligible) - set(poses))
    if missing:
        raise ValueError(f"Eligible images absent from COLMAP model: {missing[:5]}")
    centres = np.asarray([-qvec_to_rotation(poses[name][0]).T @ poses[name][1] for name in eligible])
    centre = centres.mean(axis=0)
    _, _, right_axes = np.linalg.svd(centres - centre, full_matrices=False)
    axis_u, axis_v = right_axes[:2]
    angles = np.arctan2((centres - centre) @ axis_v, (centres - centre) @ axis_u)

    sector_centre = math.radians(args.centre_degrees)
    half_coverage = math.radians(args.coverage_degrees) / 2
    within_sector = [
        index for index, angle in enumerate(angles)
        if abs(signed_circular_difference(angle, sector_centre)) <= half_coverage + 1e-12
    ]
    if len(within_sector) < args.count:
        raise ValueError(f"Sector contains only {len(within_sector)} eligible images, fewer than requested {args.count}")

    relative_targets = [
        -half_coverage + (index + 0.5) * (2 * half_coverage) / args.count
        for index in range(args.count)
    ]
    selected_indices = []
    for relative_target in relative_targets:
        target = sector_centre + relative_target
        candidates = sorted(
            (abs(signed_circular_difference(angles[index], target)), index)
            for index in within_sector
            if index not in selected_indices
        )
        selected_indices.append(candidates[0][1])

    selected = [eligible[index] for index in selected_indices]
    start = args.centre_degrees - args.coverage_degrees / 2
    end = args.centre_degrees + args.coverage_degrees / 2
    manifest = {
        "manifest_version": 1,
        "scene": baseline["scene"],
        "purpose": "static sparse-view angular-coverage study with frozen baseline test split",
        "base_manifest": str(args.baseline_manifest),
        "base_manifest_sha256": sha256(args.baseline_manifest),
        "reconstruction": baseline["reconstruction"],
        "selection": {
            "strategy": "uniform_contiguous_camera_center_azimuth",
            "training_view_count": args.count,
            "eligible_training_view_count": len(eligible),
            "sector_eligible_training_view_count": len(within_sector),
            "angle_convention": "camera centres projected to the first two PCA axes about their mean; PCA azimuth is wrapped to [-180, 180) degrees",
            "sector_centre_degrees": args.centre_degrees,
            "sector_coverage_degrees": args.coverage_degrees,
            "sector_start_degrees": start,
            "sector_end_degrees": end,
            "pca_axis_u": axis_u.tolist(),
            "pca_axis_v": axis_v.tolist(),
            "camera_center_mean": centre.tolist(),
            "target_relative_azimuth_degrees": [round(math.degrees(value), 6) for value in relative_targets],
        },
        "train_images": selected,
        "test_images": baseline["test_images"],
        "excluded_eligible_train_images": sorted(set(eligible) - set(selected)),
        "created_utc": datetime.now(timezone.utc).isoformat(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {len(selected)} train / {len(manifest['test_images'])} test images")
    print(f"Sector: centre={args.centre_degrees:g}°, coverage={args.coverage_degrees:g}°, [{start:g}°, {end:g}°]")
    for target, index in zip(relative_targets, selected_indices):
        print(f"relative {math.degrees(target):8.3f}°  {eligible[index]}")


if __name__ == "__main__":
    main()
