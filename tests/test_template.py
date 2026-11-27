"""Renderização, preservação na adoção e atualização real entre tags Git."""

from __future__ import annotations

import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest
import yaml
from copier import run_copy, run_update

ROOT = Path(__file__).resolve().parents[1]
ANSWERS = ".copier-answers.python-standard.yml"


def git(path, *arguments):
    return subprocess.check_output(["git", "-C", str(path), *arguments], text=True).strip()


def initialize(path):
    git(path, "init", "-b", "main")
    git(path, "config", "user.name", "Template tests")
    git(path, "config", "user.email", "template-tests@example.invalid")


def commit(path):
    git(path, "add", ".")
    git(path, "diff", "--cached", "--check")
    git(path, "commit", "-m", "test snapshot")


@pytest.fixture
def source(tmp_path):
    path = tmp_path / "template"
    shutil.copytree(
        ROOT, path, ignore=shutil.ignore_patterns(".git", ".cache", ".venv", "__pycache__")
    )
    initialize(path)
    commit(path)
    git(path, "tag", "v0.1.0")
    return path


@pytest.mark.parametrize("profile", ["base", "cli", "api", "ai"])
@pytest.mark.parametrize("mode", ["new", "adopt"])
def test_profiles_render_valid_configuration(source, tmp_path, profile, mode):
    destination = tmp_path / "output"
    run_copy(
        str(source),
        destination,
        data={
            "mode": mode,
            "profile": profile,
            "package_name": "example_app",
            "project_name": "Example App",
        },
        defaults=True,
        quiet=True,
    )
    base = destination / ".project-standard" if mode == "adopt" else destination
    project = tomllib.loads((base / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["name"] == "example-app"
    assert project["project"]["requires-python"] == ">=3.12"
    required = project["tool"]["uv"]["required-environments"]
    assert (
        "sys_platform == 'win32' and platform_machine == 'AMD64' and python_version > '3.12'"
        in required
    )
    assert (
        "sys_platform == 'linux' and platform_machine == 'x86_64' and python_version > '3.12'"
        in required
    )
    assert (
        "sys_platform == 'win32' and platform_machine == 'AMD64' and python_version == '3.12'"
        in required
    )
    assert (
        "sys_platform == 'linux' and platform_machine == 'x86_64' and python_version == '3.12'"
        in required
    )
    workflow = yaml.load(
        (base / ".github/workflows/ci.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader
    )
    assert "pull_request" in workflow["on"]
    assert workflow["jobs"]["quality"]["runs-on"] == "${{ matrix.os }}"
    answers = yaml.safe_load((destination / ANSWERS).read_text(encoding="utf-8"))
    assert answers["_commit"] == "v0.1.0"
    assert answers["mode"] == mode
    if mode == "adopt":
        assert not (destination / "src").exists()
        assert not (destination / "pyproject.toml").exists()
    else:
        package = base / "src/example_app"
        assert (package / "cli.py").exists() == (profile == "cli")
        assert (package / "api.py").exists() == (profile == "api")
        assert (
            "fastapi>=0.115,<1" in project["project"]["dependencies"]
            if profile == "api"
            else not project["project"]["dependencies"]
        )


def test_adoption_preserves_existing_code_config_and_secrets(source, tmp_path):
    destination = tmp_path / "existing"
    destination.mkdir()
    originals = {
        "pyproject.toml": b"existing config",
        "AGENTS.md": b"domain instructions",
        "README.md": b"existing docs",
        ".env": b"SECRET=synthetic",
        "application.py": b"print('existing')",
    }
    for name, content in originals.items():
        (destination / name).write_bytes(content)
    run_copy(
        str(source),
        destination,
        data={
            "mode": "adopt",
            "package_name": "existing_app",
            "python_version": "3.10",
            "ci_platform": "windows-latest",
        },
        defaults=True,
        quiet=True,
    )
    for name, content in originals.items():
        assert (destination / name).read_bytes() == content
    assert (destination / ".project-standard/AGENTS.md").is_file()
    assert not (destination / ".github").exists()
    project = tomllib.loads(
        (destination / ".project-standard/pyproject.toml").read_text(encoding="utf-8")
    )
    assert project["tool"]["uv"]["required-environments"] == [
        "sys_platform == 'win32' and platform_machine == 'AMD64' and python_version > '3.10'",
        "sys_platform == 'win32' and platform_machine == 'AMD64' and python_version == '3.10'",
    ]


@pytest.mark.parametrize("name", ["../escape", "class", "with-dash", "café", "UpperCase"])
def test_invalid_package_name_is_rejected(source, tmp_path, name):
    with pytest.raises(ValueError):
        run_copy(
            str(source),
            tmp_path / "invalid",
            data={"package_name": name},
            defaults=True,
            quiet=True,
        )


@pytest.mark.parametrize("mode", ["new", "adopt"])
def test_update_changes_template_reference_and_preserves_local_customization(
    source, tmp_path, mode
):
    destination = tmp_path / "consumer"
    destination.mkdir()
    if mode == "adopt":
        (destination / "README.md").write_text(
            "Original application documentation\n", encoding="utf-8"
        )
    run_copy(
        str(source),
        destination,
        data={"mode": mode, "package_name": "consumer_app"},
        defaults=True,
        quiet=True,
    )
    initialize(destination)
    commit(destination)
    user_code = destination / "local_feature.py"
    user_code.write_text("FEATURE = 'preserve'\n", encoding="utf-8")
    readme = destination / "README.md"
    readme.write_text(
        readme.read_text(encoding="utf-8") + "\nLocal project notes\n", encoding="utf-8"
    )
    commit(destination)
    previous = git(destination, "rev-parse", "HEAD")
    fragment = source / "fragments/CONTRIBUTING.md.jinja"
    fragment.write_text(
        fragment.read_text(encoding="utf-8") + "\nNova orientação do template.\n", encoding="utf-8"
    )
    commit(source)
    git(source, "tag", "v0.2.0")
    run_update(destination, answers_file=ANSWERS, defaults=True, overwrite=True, quiet=True)
    base = destination / ".project-standard" if mode == "adopt" else destination
    assert "Nova orientação" in (base / "CONTRIBUTING.md").read_text(encoding="utf-8")
    assert "Local project notes" in readme.read_text(encoding="utf-8")
    assert user_code.read_text(encoding="utf-8") == "FEATURE = 'preserve'\n"
    assert git(destination, "rev-parse", "HEAD") == previous
    assert (
        yaml.safe_load((destination / ANSWERS).read_text(encoding="utf-8"))["_commit"] == "v0.2.0"
    )
    assert not list(destination.rglob("*.rej"))
