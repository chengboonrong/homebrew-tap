"""Update the cask from the latest stable Mac release without executing the download."""

import hashlib
import json
import os
import plistlib
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = "chengboonrong/printer-simulator"
ZIP = "Printer-Simulator-macOS-universal.zip"
CASK = Path("Casks/printer-simulator.rb")


def verify_archive(tag, digest):
    url = f"https://github.com/{REPO}/releases/download/{tag}/{ZIP}"
    with tempfile.TemporaryDirectory() as folder:
        archive = Path(folder) / ZIP
        subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", archive, url], check=True)
        with archive.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                sys.exit("Downloaded ZIP does not match GitHub's SHA-256")
        with zipfile.ZipFile(archive) as bundle:
            contents = "Printer Simulator.app/Contents/"
            info = plistlib.loads(bundle.read(contents + "Info.plist"))
            if info["CFBundleShortVersionString"] != tag[1:]:
                sys.exit("App version does not match release tag")
            if info["CFBundleIdentifier"] != "local.printersimulator.tml100":
                sys.exit("Unexpected app bundle identifier")
            executable = info["CFBundleExecutable"]
            if not executable or "/" in executable or not bundle.getinfo(contents + "MacOS/" + executable).file_size:
                sys.exit("Invalid app executable")
        print(f"Verified {ZIP} for {tag} (SHA-256 {digest})")


def update(release):
    tag = release["tag_name"]
    number = r"(?:0|[1-9][0-9]*)"
    if release["draft"] or release["prerelease"] or not re.fullmatch(rf"v{number}\.{number}\.{number}", tag):
        sys.exit("Expected a stable vMAJOR.MINOR.PATCH release")

    text = CASK.read_text()
    (current,) = re.findall(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', text, re.M)
    (previous,) = re.findall(r'^  sha256 "([a-f0-9]{64})"$', text, re.M)
    version = tag[1:]
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        print(f"Skipping {tag}, already at {current}")
        return

    asset = next((a for a in release["assets"] if a["name"] == ZIP and a["state"] == "uploaded"), None)
    if not asset or not re.fullmatch(r"sha256:[a-f0-9]{64}", asset.get("digest") or ""):
        sys.exit(f"Missing {ZIP} or SHA-256 on {tag}")
    digest = asset["digest"].removeprefix("sha256:")
    if version == current:
        if digest != previous:
            sys.exit(f"Checksum changed for {tag}. Publish a new version instead.")
        if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
            verify_archive(tag, digest)
        print(f"Printer Simulator {current} is up to date.")
        return

    verify_archive(tag, digest)
    text = text.replace(f'  version "{current}"', f'  version "{version}"', 1)
    CASK.write_text(text.replace(f'  sha256 "{previous}"', f'  sha256 "{digest}"', 1))
    print(f"Updated Printer Simulator from {current} to {version}")


if __name__ == "__main__":
    update(json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/releases/latest"])))
