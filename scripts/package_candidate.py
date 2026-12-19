"""Package build-only evidence, not a flashable or authorized release."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil


def package(build, output, sha, image):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Expected exact Git commit SHA")
    if output.exists():
        raise FileExistsError(output)
    binary = build / "kaori_seeed.bin"
    if not binary.is_file() or not binary.stat().st_size:
        raise ValueError("Missing application binary")
    output.mkdir(parents=True)
    shutil.copyfile(binary, output / "kaori_seeed.bin")
    metadata = {
        "source_sha": sha,
        "sdk_image": image,
        "target": "esp32s3",
        "classification": "build-only; NOT approved for flashing or release",
    }
    (output / "build-evidence.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
        for p in sorted(output.iterdir())
    ]
    (output / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--image", required=True)
    args = parser.parse_args()
    package(args.build, args.output, args.sha, args.image)
