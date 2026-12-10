"""Exercise the release wheel as a pip-only consumer outside the source checkout."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

# Run this probe with the clean venv's interpreter, isolated from the caller's sys.path.
IMPORT_PROBE = """\
import sys
import sysconfig
from importlib.metadata import version
from pathlib import Path

import tonesoul
from tonesoul.council import PreOutputCouncil
from tonesoul.shared.genesis import Genesis

installed = version("tonesoul52")
if not Path(tonesoul.__file__).resolve().is_relative_to(Path(sysconfig.get_path("purelib")).resolve()):
    raise SystemExit("tonesoul was imported from outside the smoke-test environment")
if installed != tonesoul.__version__ or (sys.argv[1] and sys.argv[1] != "v" + installed):
    raise SystemExit(f"version mismatch: tag={sys.argv[1]!r}, wheel={installed}, module={tonesoul.__version__}")
print(f"Installed tonesoul52 {installed}: {Genesis.AUTONOMOUS.value}, {PreOutputCouncil.__name__}", flush=True)
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheel", type=Path)
    parser.add_argument(
        "--tag", default="", help="require the wheel version to match this v-prefixed tag"
    )
    args = parser.parse_args()
    wheel = args.wheel.resolve(strict=True)
    if wheel.suffix != ".whl":
        parser.error("expected a built wheel")

    env = os.environ.copy()
    for name in ("PYTHONHOME", "PYTHONPATH", "VIRTUAL_ENV"):
        env.pop(name, None)
    env["PYTHONUTF8"] = "1"
    env["TONESOUL_FORCE_FILE_STORE"] = "1"
    with tempfile.TemporaryDirectory(prefix="tonesoul-wheel-") as tmp:
        work = Path(tmp).resolve()
        if work.is_relative_to(Path(__file__).resolve().parents[1]):
            raise SystemExit("set the temporary directory to a path outside the checkout")

        def run(*cmd: str | Path, capture: bool = False) -> subprocess.CompletedProcess:
            return subprocess.run(
                cmd, cwd=work, env=env, check=True, stdout=subprocess.PIPE if capture else None
            )

        venv = work / "venv"
        run(sys.executable, "-I", "-m", "venv", venv)
        scripts = venv / ("Scripts" if os.name == "nt" else "bin")
        python = scripts / ("python.exe" if os.name == "nt" else "python")
        cli = scripts / ("ts.exe" if os.name == "nt" else "ts")
        run(python, "-I", "-m", "pip", "install", str(wheel))
        run(python, "-I", "-m", "pip", "check")
        run(python, "-I", "-c", IMPORT_PROBE, args.tag)
        for command in ((), ("council",), ("validate",)):
            run(cli, *command, "--help")

        result = run(
            cli,
            "council",
            "--mode",
            "rules",
            "--draft",
            "Pure water freezes at zero degrees Celsius at standard atmospheric pressure.",
            "--intent",
            "Check the claim about pure water freezing at zero degrees Celsius at standard atmospheric pressure.",
            capture=True,
        )
        try:
            verdict = json.loads(result.stdout)
        except ValueError as exc:
            raise SystemExit(f"Invalid Council JSON ({exc}): {result.stdout[:300]!r}") from exc
        if verdict.get("verdict") not in {"approve", "refine", "declare_stance", "block"}:
            raise SystemExit(f"unexpected Council verdict: {verdict!r}")
        divergence = verdict.get("divergence")
        if not isinstance(divergence, dict) or not any(
            isinstance(divergence.get(key), list) and divergence[key]
            for key in ("agree", "concern", "object")
        ):
            raise SystemExit(f"Council returned no perspective votes: {verdict!r}")
        print(f"rules Council: {verdict['verdict']}", flush=True)


if __name__ == "__main__":
    main()
