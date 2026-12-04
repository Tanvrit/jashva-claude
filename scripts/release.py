"""Publish a patch commit and its immutable tag together from trusted main."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

MANIFEST = Path("plugins/jashva-preview/.claude-plugin/plugin.json")
ICON = MANIFEST.with_name("icon.png")
RECORD = Path("release.json")
APPROVED_ICON = "dc77fdd78854d54c9bb8593a6775981703e7b9a9d41af51854139bcb7ecd4f7f"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def release():
    git("fetch", "origin", "refs/heads/main:refs/remotes/origin/main", "--tags")
    source = git("rev-parse", "HEAD")
    manifest = json.loads(MANIFEST.read_text())
    match = re.fullmatch(r"1\.1\.(0|[1-9][0-9]*)", manifest["version"])
    if not match or manifest["displayName"] != "Jashva":
        raise ValueError("Expected the Jashva production manifest on the 1.1 release line")
    if hashlib.sha256(ICON.read_bytes()).hexdigest() != APPROVED_ICON:
        raise ValueError("Unrecognized Jashva brand asset")
    if manifest["mcpServers"]["jashva-preview"]["url"] != "https://mcp.jashva.com/v2/public/mcp":
        raise ValueError("Unexpected public connector")
    # An atomic push either installed both refs or neither. A retry of the
    # source SHA can observe its release even after a later release was made.
    for tag in git("tag", "--list", "v1.1.*", "--sort=-version:refname").splitlines():
        record = json.loads(git("show", f"{tag}:release.json"))
        if source in (record["source"], git("rev-list", "-1", tag)):
            print(f"Already released {tag}")
            return
    if source != git("rev-parse", "origin/main"):
        print("A newer main commit owns the next deployment")
        return
    version = f"1.1.{int(match[1]) + 1}"
    tag = "v" + version
    manifest["version"] = version
    write_json(MANIFEST, manifest)
    write_json(RECORD, {"version": version, "source": source, "iconSha256": APPROVED_ICON})
    git("add", str(MANIFEST), str(RECORD))
    git("commit", "-m", f"Release Jashva {version}", "-m", f"Source: {source}")
    git("tag", tag)
    git("push", "--atomic", "origin", "HEAD:refs/heads/main", f"refs/tags/{tag}")
    print(f"Released {version} from {source}")


if __name__ == "__main__":
    release()
