"""Prepare a Canyon Clash release, keeping all three client manifests in step."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/canyon-clash"
MANIFEST = PLUGIN / "plugin.json"


def version(text):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", text):
        raise ValueError("Use a release number like 1.2.1")
    return tuple(map(int, text.split(".")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_version", nargs="?", help="Omit to check the current release")
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    current = version(data["version"])
    if args.new_version:
        if version(args.new_version) <= current:
            parser.error("Choose a higher version")
        data["version"] = args.new_version

    interface = data["extensions"]["com.openai"]["interface"]
    if data["name"] != PLUGIN.name or len(interface["shortDescription"]) > 30:
        parser.error("Check the plugin name and subtitle")
    for path in [interface["logo"], interface["composerIcon"], "skills/canyon-clash-weekly/SKILL.md"]:
        if not (PLUGIN / path).is_file():
            parser.error(f"Missing {path}")

    shared = {key: data[key] for key in ("name", "version", "description", "author")}
    outputs = {
        MANIFEST: data,
        PLUGIN / ".codex-plugin/plugin.json": dict(shared, skills="./skills/", interface=interface),
        PLUGIN / ".claude-plugin/plugin.json": shared,
    }
    for path, content in outputs.items():
        if path != MANIFEST:
            # Keep any additional client-specific settings when updating shared fields.
            existing = json.loads(path.read_text(encoding="utf-8"))
            content = {**existing, **content}
        if args.new_version:
            path.write_text(json.dumps(content, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        elif json.loads(path.read_text(encoding="utf-8")) != content:
            parser.error(f"{path.relative_to(ROOT)} differs from plugin.json")
    print(f"Canyon Clash {data['version']} ready")


if __name__ == "__main__":
    main()
