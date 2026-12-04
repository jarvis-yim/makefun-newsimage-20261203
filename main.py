#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261203.

Writes the pre-built front-page image (entry.png, bundled in this
repository) to /output/entry.png. The copy is byte-for-byte identical
on every run. Standard library only; no network access.
"""

import hashlib
import os
import shutil

EXPECTED_SHA256 = "1f2c630eefe95c980b2476ce79a19cf567767416ab232366c908561fe32f953b"


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_copy(source, destination):
    """Check the copied file is byte-for-byte identical to the source."""
    source_hash = _sha256_file(source)
    destination_hash = _sha256_file(destination)
    if source_hash != EXPECTED_SHA256 or destination_hash != EXPECTED_SHA256:
        raise SystemExit(
            "copy verification failed: "
            f"{source} sha256={source_hash}, "
            f"{destination} sha256={destination_hash}, "
            f"expected={EXPECTED_SHA256}"
        )


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    verify_copy(source, "/output/entry.png")


if __name__ == "__main__":
    main()
