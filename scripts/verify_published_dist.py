"""Compare the wheel and sdist accepted by PyPI with the files tested by this workflow."""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    parser.add_argument("--index", choices=("pypi.org", "test.pypi.org"), required=True)
    args = parser.parse_args()
    (wheel,) = args.dist.glob("*.whl")
    (sdist,) = args.dist.glob("*.tar.gz")
    project, version, *_ = wheel.name.split("-")
    expected = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in (wheel, sdist)}
    url = f"https://{args.index}/pypi/{project}/{version}/json"

    for attempt in range(6):
        try:
            with urlopen(url, timeout=15) as response:
                files = json.load(response)["urls"]
            actual = {
                entry["filename"]: entry["digests"]["sha256"]
                for entry in files
                if not entry.get("yanked")
            }
            for name, digest in expected.items():
                if name in actual and actual[name] != digest:
                    raise SystemExit(f"{name}: published SHA-256 differs from the tested artifact")
            if expected.keys() <= actual.keys():
                for name, digest in expected.items():
                    print(f"{digest}  {name}")
                return
        except HTTPError as exc:
            if exc.code not in (404, 429) and exc.code < 500:
                raise
        except (URLError, TimeoutError):
            if attempt == 5:
                raise
        if attempt < 5:
            time.sleep(5)
    raise SystemExit(f"{url}: both tested files did not appear on the index")


if __name__ == "__main__":
    main()
