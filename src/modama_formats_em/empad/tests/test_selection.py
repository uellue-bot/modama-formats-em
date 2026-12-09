"""Format selection with this collection (spec format-selection,
"A collection switched off as a whole"), run as a subprocess like a user would."""

import json
import subprocess
import sys

from .. import cheat


def formats(*args) -> list[str]:
    """The types of the records, sorted."""
    run = subprocess.run(
        [sys.executable, "-m", "modama_formats", "records", "--jsonl", *args],
        check=True,
        capture_output=True,
        timeout=120,
    )
    return sorted(json.loads(line)["type"] for line in run.stdout.splitlines())


def test_a_collection_switched_off_as_a_whole(tmp_path):
    cheat.pair(tmp_path / "scan")
    assert formats(str(tmp_path)) == ["application/x.empad+xml"]
    # Its MIME definitions are off too: the raw file is not application/x.empad-raw
    assert formats("--ignore", "em", str(tmp_path)) == [
        "application/octet-stream",
        "application/xml",
    ]
    # Only the format ignored: the definitions stay, the files are classified by name
    assert formats("--ignore", "em/empad", str(tmp_path)) == [
        "application/x.empad+xml",
        "application/x.empad-raw",
    ]
