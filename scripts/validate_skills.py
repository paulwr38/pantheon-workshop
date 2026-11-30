"""Validate distributable skill structure and local Markdown links."""
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"rodin", "socrate", "dedale", "argos"}

def main():
    editions = {
        "English": (ROOT / "skills", "project-memory.md"),
        "French": (ROOT / "locales/fr/skills", "memoire-projet.md"),
    }
    for language, (base, memory_name) in editions.items():
        folders = {p.name for p in base.iterdir() if p.is_dir()}
        assert folders == EXPECTED, f"Unexpected {language} packages: {folders}"
        for name in sorted(EXPECTED):
            folder = base / name
            body = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
            parts = body.split("---", 2)
            assert len(parts) == 3 and not parts[0].strip(), f"Frontmatter: {language}/{name}"
            meta = yaml.safe_load(parts[1])
            assert meta["name"] == name and isinstance(meta["description"], str) and meta["description"].strip()
            ui = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8-sig"))
            assert 25 <= len(ui["interface"]["short_description"]) <= 64, name
            assert ui["policy"]["allow_implicit_invocation"] is True, name
        a = (base / "socrate/references" / memory_name).read_bytes()
        b = (base / "dedale/references" / memory_name).read_bytes()
        assert a == b, f"Shared {language} memory protocols diverge"
    checked = 0
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8-sig")):
            if "://" in target or target.startswith("#"):
                continue
            relative = target.split("#", 1)[0]
            resolved = (path.parent / relative).resolve()
            assert resolved.is_relative_to(ROOT) and resolved.exists(), f"Broken link: {path.name}: {target}"
            checked += 1
    print(f"8 packages valid (English + French); {checked} local links checked; memory copies match.")

if __name__ == "__main__":
    main()
