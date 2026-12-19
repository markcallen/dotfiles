#!/usr/bin/env python3
"""Check agent-rule entrypoints and exercise Dotbot links in a disposable home."""

import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent.parent
VENDORED_YAML = ROOT / "dotbot" / "lib" / "pyyaml" / "lib3"
if not (VENDORED_YAML / "yaml" / "__init__.py").is_file():
    raise RuntimeError("Initialize recursive Dotbot submodules before checking agent rules")
sys.path.insert(0, str(VENDORED_YAML))
import yaml  # noqa: E402 - use Dotbot's pinned YAML parser


EXPECTED = {
    "~/.agents": ROOT / "agents",
    "~/.codex/AGENTS.md": ROOT / "agents" / "AGENTS.md",
    "~/.claude/CLAUDE.md": ROOT / "agents" / "AGENTS.md",
}


def check_core_references():
    """Every file the core routes to must exist, and every stage file must be routed."""
    agents = ROOT / "agents"
    core = (agents / "AGENTS.md").read_text(encoding="utf-8")
    named = set(re.findall(r"`([A-Za-z0-9_-]+\.md)`", core))
    stages = {path.name for path in (agents / "sdlc").glob("*.md")}
    for name in sorted(named):
        if not ((agents / name).is_file() or (agents / "sdlc" / name).is_file()):
            raise AssertionError("Core names a missing file: " + name)
    unrouted = stages - named
    if unrouted:
        raise AssertionError("Stage files not routed from the core: " + ", ".join(sorted(unrouted)))
    for stage in sorted(stages):
        text = (agents / "sdlc" / stage).read_text(encoding="utf-8")
        targets = re.findall(r"`\.\./([A-Za-z0-9_-]+\.md)`", text)
        targets += re.findall(r"`(\d\d-[a-z-]+\.md)`", text)
        for target in targets:
            if not ((agents / target).is_file() or (agents / "sdlc" / target).is_file()):
                raise AssertionError(stage + " names a missing file: " + target)


def main():
    config = yaml.safe_load((ROOT / "install.conf.yaml").read_text(encoding="utf-8"))
    links = next(item["link"] for item in config if isinstance(item, dict) and "link" in item)
    for destination, source in EXPECTED.items():
        if destination not in links:
            raise AssertionError("Missing installer mapping: " + destination)
        settings = links[destination] or {}
        actual_source = ROOT / settings.get("path", destination.replace("~/.", ""))
        if actual_source.resolve() != source.resolve() or not source.exists():
            raise AssertionError("Incorrect or missing source for " + destination)

    check_core_references()

    with tempfile.TemporaryDirectory(prefix="agent-rules-") as temporary:
        home = Path(temporary) / "home"
        home.mkdir()
        isolated = Path(temporary) / "links.yaml"
        isolated.write_text(
            yaml.safe_dump([{"link": {key: links[key] for key in EXPECTED}}]),
            encoding="utf-8",
        )
        environment = os.environ.copy()
        environment["HOME"] = str(home)
        result = subprocess.run(
            [sys.executable, str(ROOT / "dotbot" / "bin" / "dotbot"),
             "-d", str(ROOT), "-c", str(isolated)],
            cwd=temporary,
            env=environment,
            timeout=30,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        if result.returncode:
            raise AssertionError("Disposable-home Dotbot failed:\n" + result.stdout)
        for destination, source in EXPECTED.items():
            linked = home / destination.replace("~/", "")
            if not linked.is_symlink() or linked.resolve() != source.resolve():
                raise AssertionError("Disposable-home link failed: " + destination)

    print("Agent-rule sources, stage routing, and disposable-home Dotbot links passed")


if __name__ == "__main__":
    main()
