#!/usr/bin/env python3
"""Build the ZIPs ChatGPT accepts from this repo.

Writes to dist/chatgpt/:

    <plugin>-<version>.zip   The plugin package to upload at
                             https://platform.openai.com/plugins: plugin.json,
                             mcp.json, assets/ and skills/ at the archive root.
    skills/<skill>.zip       One standalone skill each, for ChatGPT's
                             Skills > Add > Upload from your computer.

ChatGPT handles each skill as its own bundle, so a skill can't count on the
playbooks in the repo's shared references/ travelling with it. The build copies
the playbooks a skill cites into that skill's own references/ and points its
SKILL.md at them. The repo keeps the single shared copy.

Usage:
    python3 scripts/build-chatgpt-zips.py

Requires only the Python standard library. Run from anywhere; paths resolve
relative to this file.
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "chatgpt"

SHARED_LOCATION = "this plugin's root directory (two levels above this `SKILL.md`)"
BUNDLED_LOCATION = "this skill's directory (next to this `SKILL.md`)"
REFERENCE = re.compile(r"`(references/[\w.-]+)`")

# Claude Code extensions the Agent Skills spec doesn't define; dropped rather
# than relying on ChatGPT tolerating unknown frontmatter keys.
CLAUDE_ONLY_KEYS = ("argument-hint",)

# Limits the plugin portal enforces (skill_description_too_long,
# skill_identity_too_long).
MAX_DESCRIPTION = 1024
MAX_IDENTITY = 64

SYNCED_MANIFESTS = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json")


def fail(message: str):
    sys.exit(f"error: {message}")


def frontmatter_value(frontmatter: str, key: str, source: str) -> str:
    match = re.search(rf"^{key}:[ \t]*(\S.*)$", frontmatter, re.MULTILINE)
    if not match:
        fail(f"{source}: frontmatter needs a single-line `{key}`")
    return match.group(1).strip()


def build_skill(skill_dir: Path, plugin_name: str) -> dict[str, bytes]:
    """Return {path inside the skill folder: content} for a self-contained skill."""
    source = f"skills/{skill_dir.name}/SKILL.md"
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n") or text.count("---\n") < 2:
        fail(f"{source}: must start with YAML frontmatter between `---` lines")
    _, frontmatter, body = text.split("---\n", 2)

    name = frontmatter_value(frontmatter, "name", source)
    description = frontmatter_value(frontmatter, "description", source)
    if name != skill_dir.name:
        fail(f"{source}: name `{name}` must match its directory")
    if len(description) > MAX_DESCRIPTION:
        fail(f"{source}: description is {len(description)} characters, limit {MAX_DESCRIPTION}")
    if len(f"{plugin_name}:{name}") > MAX_IDENTITY:
        fail(f"{source}: `{plugin_name}:{name}` is over {MAX_IDENTITY} characters")

    kept = [
        line
        for line in frontmatter.splitlines(keepends=True)
        if not line.startswith(tuple(f"{key}:" for key in CLAUDE_ONLY_KEYS))
    ]

    files = {
        path.relative_to(skill_dir).as_posix(): path.read_bytes()
        for path in sorted(skill_dir.rglob("*"))
        if path.is_file() and not any(part.startswith(".") for part in path.relative_to(skill_dir).parts)
    }

    cited = sorted(set(REFERENCE.findall(body)))
    if cited and SHARED_LOCATION not in body:
        fail(
            f"{source}: cites {', '.join(cited)} but no longer says where they live with the "
            f"phrase the build rewrites: {SHARED_LOCATION!r}"
        )
    for reference in cited:
        shared = ROOT / reference
        if not shared.is_file():
            fail(f"{source}: cites {reference}, which doesn't exist")
        if reference in files:
            fail(f"{source}: {reference} exists in both the skill and the shared references/")
        files[reference] = shared.read_bytes()

    body = body.replace(SHARED_LOCATION, BUNDLED_LOCATION)
    files["SKILL.md"] = ("---\n" + "".join(kept) + "---\n" + body).encode("utf-8")
    return files


def plugin_files(manifest: dict) -> dict[str, bytes]:
    """Return the non-skill files of the plugin package, keyed by archive path."""
    paths = [ROOT / "plugin.json", ROOT / "mcp.json", ROOT / "LICENSE"]
    paths += [path for path in sorted((ROOT / "assets").rglob("*")) if path.is_file()]
    files = {
        path.relative_to(ROOT).as_posix(): path.read_bytes()
        for path in paths
        if not path.name.startswith(".")
    }

    interface = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
    for field, value in interface.items():
        if isinstance(value, str) and value.startswith("./") and value[2:] not in files:
            fail(f"plugin.json: interface.{field} points at {value}, which isn't in the package")
    return files


def write_zip(path: Path, files: dict[str, bytes]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            # Fixed timestamp and mode so the same commit always produces the same bytes.
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, files[name])
    print(f"{path.relative_to(ROOT)}  ({len(files)} files, {path.stat().st_size:,} bytes)")


def main():
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    name, version = manifest["name"], manifest["version"]
    for other in SYNCED_MANIFESTS:
        other_version = json.loads((ROOT / other).read_text(encoding="utf-8"))["version"]
        if other_version != version:
            fail(f"plugin.json is version {version} but {other} is {other_version}")

    skills = {
        skill_md.parent.name: build_skill(skill_md.parent, name)
        for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md"))
    }
    if not skills:
        fail("no skills found under skills/")

    package = plugin_files(manifest)
    for skill, files in skills.items():
        package.update({f"skills/{skill}/{path}": content for path, content in files.items()})

    shutil.rmtree(OUT, ignore_errors=True)
    write_zip(OUT / f"{name}-{version}.zip", package)
    for skill, files in skills.items():
        write_zip(
            OUT / "skills" / f"{skill}.zip",
            {f"{skill}/{path}": content for path, content in files.items()},
        )


if __name__ == "__main__":
    main()
