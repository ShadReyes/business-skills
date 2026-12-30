import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from install import ROOT, catalog

skills = catalog()
cases = json.loads((ROOT / "evaluations/cases.json").read_text())
router = (skills["ask-business"] / "SKILL.md").read_text()
assert skills and set(skills) == set(cases)
for name, folder in skills.items():
    assert re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64
    front, body = (folder / "SKILL.md").read_text().split("---\n", 2)[1:]
    lines = front.splitlines()
    assert lines[0] == "name: " + name and lines[1].startswith("description: ")
    assert json.loads(lines[1][13:]) and body.strip()
    assert name in router and cases[name]["prompt"] and cases[name]["accept"]
    doc = Path("docs") / folder.parent.name / (name + ".md")
    assert (ROOT / doc).is_file() and str(doc) in (ROOT / "README.md").read_text()
for file in ROOT.rglob("*.md"):
    if set(file.relative_to(ROOT).parts) & {".local", ".git", "runs"}:
        continue
    for link in re.findall(r'\]\(([^)#]+)\)', file.read_text()):
        if "://" not in link:
            assert (file.parent / link).exists(), (file, link)
with tempfile.TemporaryDirectory() as tmp:
    cmd = [sys.executable, str(ROOT / "scripts/install.py"), *skills]
    subprocess.run(cmd, cwd=tmp, check=True, stdout=subprocess.PIPE)
    for name, source in skills.items():
        dest = Path(tmp) / ".agents/skills" / name / "SKILL.md"
        assert dest.read_bytes() == (source / "SKILL.md").read_bytes()
    dest.write_text("operator edit")
    repeat = subprocess.run(cmd, cwd=tmp, capture_output=True)
    assert repeat.returncode and b"Already installed" in repeat.stderr and dest.read_text() == "operator edit"
print(f"Verified {len(skills)} skills, guides, cases, links and isolated installation")

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, str(ROOT / "scripts/install.py"), "develop-brand"],
                   cwd=tmp, check=True, stdout=subprocess.PIPE)
    installed = Path(tmp) / ".agents/skills"
    for name in ("develop-brand", "setup-business", "structured-interview", "design-logo",
                 "create-brand-package", "create-brand-skill", "business-retro"):
        assert (installed / name / "SKILL.md").is_file(), name
    for path in ("design-logo/exports.md", "develop-brand/feedback.md"):
        assert (installed / path).is_file()
print("Verified standalone develop-brand installation with supporting skills")
