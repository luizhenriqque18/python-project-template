"""Gera cada perfil e executa o mesmo contrato de qualidade dos consumidores."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from copier import run_copy

ROOT = Path(__file__).resolve().parents[1]


def run(arguments: list[str], cwd: Path, env: dict[str, str]) -> None:
    subprocess.run(arguments, cwd=cwd, env=env, check=True, timeout=300)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profiles",
        nargs="+",
        choices=["base", "cli", "api", "ai"],
        default=["base", "cli", "api", "ai"],
    )
    args = parser.parse_args()
    cache = ROOT / ".cache"
    cache.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="generated-", dir=cache))
    env = {
        **os.environ,
        "UV_CACHE_DIR": str(cache / "uv"),
        "UV_LINK_MODE": "copy",
        "PYTHONPYCACHEPREFIX": str(cache / "python"),
    }
    env.pop("VIRTUAL_ENV", None)
    for profile in args.profiles:
        destination = work / profile
        package = f"sample_{profile}"
        run_copy(
            str(ROOT),
            destination,
            data={
                "project_name": f"Sample {profile}",
                "package_name": package,
                "profile": profile,
                "mode": "new",
            },
            defaults=True,
            quiet=True,
            vcs_ref="HEAD",
        )
        run(["git", "init", "-b", "main"], destination, env)
        run(["uv", "lock"], destination, env)
        run(
            ["uv", "sync", "--locked", "--extra", "dev", "--python", sys.executable],
            destination,
            env,
        )
        for arguments in (
            ["ruff", "check", "."],
            ["ruff", "format", "--check", "."],
            ["python", "-m", "pytest", "tests/"],
        ):
            run(["uv", "run", "--no-sync", *arguments], destination, env)
        run(["uv", "build", "--wheel", "--out-dir", ".cache/dist"], destination, env)
        wheel = next((destination / ".cache/dist").glob("*.whl"))
        code = (
            "import importlib,sys; sys.path.insert(0,sys.argv[1]); "
            "m=importlib.import_module(sys.argv[2]); "
            "assert m.__file__.startswith(sys.argv[1]), m.__file__"
        )
        run(
            ["uv", "run", "--no-sync", "python", "-I", "-c", code, str(wheel), package],
            destination,
            env,
        )
        if profile == "cli":
            entrypoint = (
                "from importlib.metadata import distribution; "
                "entry = next(e for e in distribution('sample-cli').entry_points "
                "if e.group == 'console_scripts' and e.name == 'sample-cli'); "
                "raise SystemExit(entry.load()())"
            )
            run(
                ["uv", "run", "--no-sync", "python", "-I", "-c", entrypoint, "--help"],
                destination,
                env,
            )
        print(f"Perfil {profile}: lock, instalação, lint, testes e wheel aprovados.", flush=True)
    print(f"Artefatos de validação: {work}")


if __name__ == "__main__":
    main()
