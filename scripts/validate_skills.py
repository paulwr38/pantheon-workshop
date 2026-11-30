"""Validate distributable skill structure and local Markdown links."""
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"rodin", "socrate", "dedale", "argos"}

def main():
    folders = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    assert folders == EXPECTED, f"Unexpected packages: {folders}"
    for name in sorted(EXPECTED):
        folder = ROOT / "skills" / name
        body = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
        parts = body.split("---", 2)
        assert len(parts) == 3 and not parts[0].strip(), f"Frontmatter: {name}"
        meta = yaml.safe_load(parts[1])
        assert meta["name"] == name and isinstance(meta["description"], str) and meta["description"].strip()
        ui = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8-sig"))
        assert 25 <= len(ui["interface"]["short_description"]) <= 64, name
        assert ui["policy"]["allow_implicit_invocation"] is True, name
    checked = 0
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8-sig")):
            if "://" in target or target.startswith("#"):
                continue
            relative = target.split("#", 1)[0]
            resolved = (path.parent / relative).resolve()
            assert resolved.is_relative_to(ROOT) and resolved.exists(), f"Broken link: {path.name}: {target}"
            checked += 1
    a = (ROOT / "skills/socrate/references/memoire-projet.md").read_bytes()
    b = (ROOT / "skills/dedale/references/memoire-projet.md").read_bytes()
    assert a == b, "Shared memory protocols diverge"
    print(f"4 packages valid; {checked} local links checked; memory copies match.")

if __name__ == "__main__":
    main()
