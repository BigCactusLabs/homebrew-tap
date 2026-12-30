#!/usr/bin/env python3
"""Update Formula/dead-letter.rb to a verified PyPI wheel release.

Stdlib-only helper designed for both local use and GitHub Actions
(`.github/workflows/bump-dead-letter.yml`). Resolves exact wheel resources for
the formula's declared Python version and macOS floor using isolated `pip
download --only-binary=:all:` (no sdist build hooks, no 24-hour Homebrew
resolver wait), then verifies every wheel URL and SHA-256 against PyPI JSON
metadata and confirms the target version has a published GitHub Release on
BigCactusLabs/dead-letter.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

UPSTREAM_REPO = "BigCactusLabs/dead-letter"
PYPI_PACKAGE = "dead-letter"
MCP_EXTRA_SPLIT_VERSION = (0, 6, 0)
REQUIRED_MCP_RESOURCES = frozenset({"mcp", "anyio", "pyyaml"})
STABLE_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
BOTTLE_BLOCK_RE = re.compile(r"^  bottle do\n.*?^  end\n\n?", re.M | re.S)
RESOURCE_RE = re.compile(
    r'^  resource "([^"]+)" do\n    url "([^"]+)"\n    sha256 "([0-9a-f]{64})"\n  end\n',
    re.M,
)
MACOS_FLOORS = {
    "sequoia": (15, "macosx_15_0_arm64"),
    "tahoe": (26, "macosx_26_0_arm64"),
}
FORBIDDEN_OPTIONAL_PACKAGES = frozenset(
    {
        "fastapi",
        "httpx",
        "pytest",
        "pyright",
        "ruff",
        "tiktoken",
        "typesafe",
        "typesafe-sdk",
        "watchfiles",
    }
)


def normalized(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def version_key(version: str) -> tuple[int, int, int]:
    match = STABLE_RE.fullmatch(version)
    if not match:
        raise ValueError(f"not a stable X.Y.Z version: {version!r}")
    return int(match[1]), int(match[2]), int(match[3])


def requires_mcp_extra(version: str) -> bool:
    return version_key(version) >= MCP_EXTRA_SPLIT_VERSION


def ships_ui(version: str) -> bool:
    return version_key(version) < MCP_EXTRA_SPLIT_VERSION


def migrate_formula(text: str, version: str) -> str:
    """Apply version-gated install migrations while preserving test assertions."""
    if not ships_ui(version):
        text = re.sub(r'(?:^\n)?^    rm bin/"dead-letter-ui"\n', "", text, flags=re.M)
    return text


def fetch_json(url: str, *, github_token: str | None = None) -> dict:
    headers = {"User-Agent": "bigcactuslabs-homebrew-tap-bumper/1"}
    if github_token and urlsplit(url).netloc == "api.github.com":
        headers["Authorization"] = f"Bearer {github_token}"
        headers["Accept"] = "application/vnd.github+json"
    req = Request(url, headers=headers)
    with urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_formula_meta(text: str) -> dict:
    url_match = re.search(r'^  url "([^"]+)"$', text, re.M)
    sha_match = re.search(r'^  sha256 "([0-9a-f]{64})"$', text, re.M)
    if not url_match or not sha_match:
        raise ValueError("Formula/dead-letter.rb missing top-level url or sha256")
    url = url_match[1]
    basename = Path(urlsplit(url).path).name
    ver_match = re.fullmatch(
        r"dead[_-]letter-([0-9]+\.[0-9]+\.[0-9]+)(?:-py3-none-any\.whl|\.tar\.gz)",
        basename,
    )
    if not ver_match:
        raise ValueError(f"cannot parse current version from URL {url!r}")
    py_matches = re.findall(r'^  depends_on "python@(\d+\.\d+)"$', text, re.M)
    if len(py_matches) != 1 or "depends_on arch: :arm64" not in text:
        raise ValueError("unrecognized Python/architecture contract in formula")
    macos_matches = re.findall(r'^  depends_on macos: :([a-z0-9_]+)$', text, re.M)
    if len(macos_matches) != 1 or macos_matches[0] not in MACOS_FLOORS:
        raise ValueError(f"unrecognized macOS floor in formula: {macos_matches!r}")
    floor_name = macos_matches[0]
    floor_major, target_platform = MACOS_FLOORS[floor_name]
    return {
        "version": ver_match[1],
        "url": url,
        "sha256": sha_match[1],
        "python_version": py_matches[0],
        "macos_floor": floor_name,
        "macos_major": floor_major,
        "target_platform": target_platform,
    }


def latest_pypi_stable() -> str:
    doc = fetch_json(f"https://pypi.org/pypi/{PYPI_PACKAGE}/json")
    candidates: list[str] = []
    for ver, files in doc.get("releases", {}).items():
        if not STABLE_RE.fullmatch(ver):
            continue
        if any(
            f.get("packagetype") == "bdist_wheel"
            and f.get("filename") == f"dead_letter-{ver}-py3-none-any.whl"
            and not f.get("yanked")
            for f in files
        ):
            candidates.append(ver)
    if not candidates:
        raise RuntimeError("no stable wheel release found on PyPI")
    return max(candidates, key=version_key)


def github_release_published(version: str, *, github_token: str | None) -> bool:
    url = f"https://api.github.com/repos/{UPSTREAM_REPO}/releases/tags/v{version}"
    try:
        rel = fetch_json(url, github_token=github_token)
    except HTTPError as exc:
        if exc.code == 404:
            return False
        raise
    return bool(rel.get("tag_name") == f"v{version}" and not rel.get("draft") and not rel.get("prerelease"))


def pypi_wheel_entry(package: str, version: str, filename: str) -> dict:
    doc = fetch_json(
        f"https://pypi.org/pypi/{quote(package, safe='')}/{quote(version, safe='')}/json"
    )
    matches = [
        f
        for f in doc.get("urls", [])
        if f.get("filename") == filename and f.get("packagetype") == "bdist_wheel"
    ]
    if len(matches) != 1 or matches[0].get("yanked"):
        raise RuntimeError(
            f"PyPI has no single unyanked wheel {filename!r} for {package}=={version}"
        )
    return matches[0]


def wheel_compatible(filename: str, python_version: str, max_macos_major: int) -> bool:
    if not filename.endswith(".whl"):
        return False
    parts = filename[:-4].split("-")
    if len(parts) not in (5, 6):
        return False
    target_major, target_minor = (int(x) for x in python_version.split("."))
    py_tags = parts[-3].split(".")
    abi_tags = parts[-2].split(".")
    platform_tags = parts[-1].split(".")

    def _py_abi_ok(py_tag: str, abi_tag: str) -> bool:
        if abi_tag == "none":
            if py_tag == f"py{target_major}":
                return True
            m = re.fullmatch(r"(?:py|cp)(\d)(\d+)", py_tag)
            return bool(m and int(m[1]) == target_major and int(m[2]) <= target_minor)
        if abi_tag == "abi3":
            m = re.fullmatch(r"cp(\d)(\d+)", py_tag)
            return bool(m and int(m[1]) == target_major and int(m[2]) <= target_minor)
        target_cp = f"cp{target_major}{target_minor}"
        return py_tag == target_cp and abi_tag == target_cp

    if not any(_py_abi_ok(p, a) for p in py_tags for a in abi_tags):
        return False
    for tag in platform_tags:
        if tag == "any":
            return True
        m = re.fullmatch(r"macosx_(\d+)_(\d+)_(?:arm64|universal2)", tag)
        if m and (int(m[1]), int(m[2])) <= (max_macos_major, 0):
            return True
    return False


def parse_wheel_name_version(filename: str) -> tuple[str, str]:
    if not filename.endswith(".whl"):
        raise ValueError(f"not a wheel: {filename!r}")
    parts = filename[:-4].split("-")
    if len(parts) not in (5, 6):
        raise ValueError(f"unexpected wheel filename: {filename!r}")
    return normalized(parts[0]), parts[1]


def skeleton(text: str) -> str:
    """Confirm only url, sha256, optional bottle block, and resource blocks changed."""
    text = BOTTLE_BLOCK_RE.sub("", text)
    text = RESOURCE_RE.sub("", text)
    text = re.sub(r'^  (?:url|sha256|version) "[^"\n]+"\n|^  revision \d+\n', "", text, flags=re.M)
    return "\n".join(line.rstrip() for line in text.splitlines() if line.strip())


def resolve_wheels(
    python_bin: str,
    version: str,
    *,
    python_version: str,
    max_macos_major: int,
    target_platform: str,
) -> tuple[dict, list[dict]]:
    major, minor = python_version.split(".")
    abi = f"cp{major}{minor}"
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in {"GH_TOKEN", "GITHUB_TOKEN", "HOMEBREW_GITHUB_API_TOKEN"}
        and not k.startswith("PIP_")
    }
    env["PIP_CONFIG_FILE"] = os.devnull

    requirement = f"{PYPI_PACKAGE}[mcp]=={version}" if requires_mcp_extra(version) else f"{PYPI_PACKAGE}=={version}"
    with tempfile.TemporaryDirectory(prefix="dead-letter-tap-wheels-") as tmp:
        wheel_dir = Path(tmp)
        cmd = [
            python_bin,
            "-I",
            "-m",
            "pip",
            "--isolated",
            "download",
            "--no-cache-dir",
            "--only-binary=:all:",
            "--platform",
            target_platform,
            "--python-version",
            python_version,
            "--implementation",
            "cp",
            "--abi",
            abi,
            "--index-url=https://pypi.org/simple",
            "--dest",
            str(wheel_dir),
            requirement,
        ]
        completed = subprocess.run(cmd, env=env, text=True, capture_output=True, timeout=300)
        if completed.returncode != 0:
            raise RuntimeError(
                f"pip download failed ({completed.returncode}):\n{completed.stderr or completed.stdout}"
            )

        app_entry: dict | None = None
        resources: dict[str, dict] = {}
        for path in sorted(wheel_dir.iterdir()):
            if path.is_symlink() or not path.is_file() or path.suffix != ".whl":
                raise RuntimeError(f"unexpected non-wheel download: {path.name}")
            if not wheel_compatible(path.name, python_version, max_macos_major):
                raise RuntimeError(
                    f"wheel {path.name} is incompatible with CPython {python_version} on {target_platform}"
                )
            pkg_name, pkg_ver = parse_wheel_name_version(path.name)
            if pkg_name in FORBIDDEN_OPTIONAL_PACKAGES:
                raise RuntimeError(
                    f"forbidden optional/dev package leaked into core graph: {pkg_name}=={pkg_ver}"
                )
            meta = pypi_wheel_entry(pkg_name, pkg_ver, path.name)
            with path.open("rb") as fh:
                digest = hashlib.file_digest(fh, "sha256").hexdigest()
            if digest != meta["digests"]["sha256"]:
                raise RuntimeError(f"SHA-256 mismatch for {path.name}")
            entry = {
                "name": pkg_name,
                "version": pkg_ver,
                "filename": path.name,
                "url": meta["url"],
                "sha256": digest,
            }
            if pkg_name == PYPI_PACKAGE:
                if pkg_ver != version or path.name != f"dead_letter-{version}-py3-none-any.whl":
                    raise RuntimeError(f"unexpected root wheel: {path.name}")
                app_entry = entry
            else:
                if pkg_name in resources:
                    raise RuntimeError(f"duplicate wheel resolved for {pkg_name}")
                resources[pkg_name] = entry

    if app_entry is None:
        raise RuntimeError(f"root wheel dead-letter=={version} was not downloaded")
    if requires_mcp_extra(version):
        missing = sorted(REQUIRED_MCP_RESOURCES - set(resources))
        if missing:
            raise RuntimeError(
                f"resolved graph for {requirement} is missing required MCP resources: {', '.join(missing)}"
            )
    return app_entry, [resources[k] for k in sorted(resources)]


def render_formula(before: str, app_entry: dict, resources: list[dict]) -> str:
    target_version = app_entry["version"]
    text = BOTTLE_BLOCK_RE.sub("", before)
    text = re.sub(
        r'^  url "[^"]+"\n  sha256 "[0-9a-f]{64}"\n',
        f'  url "{app_entry["url"]}"\n  sha256 "{app_entry["sha256"]}"\n',
        text,
        count=1,
        flags=re.M,
    )
    text = re.sub(r'^  revision \d+\n', "", text, count=1, flags=re.M)
    resource_blocks = "\n".join(
        f'  resource "{r["name"]}" do\n'
        f'    url "{r["url"]}"\n'
        f'    sha256 "{r["sha256"]}"\n'
        f"  end\n"
        for r in resources
    )
    matches = list(RESOURCE_RE.finditer(text))
    if not matches:
        raise ValueError("Formula/dead-letter.rb has no existing resource blocks")
    first_start = matches[0].start()
    last_end = matches[-1].end()
    after = text[:first_start] + resource_blocks + text[last_end:]
    after = migrate_formula(after, target_version)
    if any(r["name"] == "pyyaml" for r in resources) and '  depends_on "libyaml"\n' not in after:
        after = re.sub(
            r'^(  depends_on macos: :)',
            '  depends_on "libyaml"\n\\1',
            after,
            count=1,
            flags=re.M,
        )
    if skeleton(migrate_formula(before, target_version)) != skeleton(after):
        raise RuntimeError("formula structure drifted outside url/sha256/bottle/resources")
    return after


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--formula",
        type=Path,
        default=Path("Formula/dead-letter.rb"),
        help="path to Formula/dead-letter.rb",
    )
    parser.add_argument(
        "--version",
        default="",
        help="target dead-letter version (default: latest stable wheel on PyPI)",
    )
    parser.add_argument(
        "--python",
        default="",
        help="path to Homebrew Python interpreter matching formula depends_on",
    )
    parser.add_argument("--check", action="store_true", help="check only; do not download or write")
    parser.add_argument("--write", action="store_true", help="resolve wheels and rewrite formula")
    args = parser.parse_args()
    if args.check == args.write:
        parser.error("pass exactly one of --check or --write")

    github_token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    before = args.formula.read_text(encoding="utf-8")
    current = parse_formula_meta(before)
    target = args.version.strip() or latest_pypi_stable()
    target_key = version_key(target)
    current_key = version_key(current["version"])

    if target_key <= current_key:
        print(
            json.dumps(
                {
                    "status": "up-to-date",
                    "current_version": current["version"],
                    "target_version": target,
                    "needs_update": False,
                },
                indent=2,
            )
        )
        return 0

    published = github_release_published(target, github_token=github_token)
    if not published:
        print(
            json.dumps(
                {
                    "status": "awaiting-github-release",
                    "current_version": current["version"],
                    "target_version": target,
                    "needs_update": False,
                },
                indent=2,
            )
        )
        return 0 if args.check else 1

    if args.check:
        print(
            json.dumps(
                {
                    "status": "update-available",
                    "current_version": current["version"],
                    "target_version": target,
                    "python_version": current["python_version"],
                    "target_platform": current["target_platform"],
                    "needs_update": True,
                },
                indent=2,
            )
        )
        return 0

    python_bin = args.python.strip()
    if not python_bin:
        prefix = subprocess.check_output(
            ["brew", "--prefix", f"python@{current['python_version']}"],
            text=True,
        ).strip()
        python_bin = str(Path(prefix) / "bin" / f"python{current['python_version']}")

    app_entry, resources = resolve_wheels(
        python_bin,
        target,
        python_version=current["python_version"],
        max_macos_major=current["macos_major"],
        target_platform=current["target_platform"],
    )
    after = render_formula(before, app_entry, resources)
    args.formula.write_text(after, encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "status": "updated",
                "previous_version": current["version"],
                "version": target,
                "wheel_url": app_entry["url"],
                "wheel_sha256": app_entry["sha256"],
                "resource_count": len(resources),
                "target_platform": current["target_platform"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
