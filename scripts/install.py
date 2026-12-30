import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def catalog():
    result = {}
    for path in sorted((ROOT / 'skills').glob('*/*/SKILL.md')):
        area = path.parents[1].name
        name = path.parent.name
        if area in ('in-progress', 'deprecated'):
            continue
        if name in result:
            raise ValueError(f'Duplicate skill: {name}')
        result[name] = path.parent
    return result

if __name__ == '__main__':
    skills = catalog()
    parser = argparse.ArgumentParser(description='Copy selected skills to this project')
    parser.add_argument('names', nargs='+', choices=sorted(skills))
    args = parser.parse_args()
    target = Path.cwd() / '.agents' / 'skills'
    if target.is_symlink() or target.parent.is_symlink():
        parser.error('Use a project-local directory without symlinks')
    requested = list(args.names)
    if "develop-brand" in requested:
        requested.extend(["setup-business", "structured-interview", "design-logo",
                          "create-brand-package", "create-brand-skill", "business-retro"])
    selected = list(dict.fromkeys(requested))
    for name in selected:
        if (target / name).exists() or (target / name).is_symlink():
            parser.error(f'Already installed: {name}')
        if any(path.is_symlink() for path in [skills[name], *skills[name].rglob('*')]):
            parser.error(f'Unexpected source link in {name}')
    if (ROOT / '.git').exists():
        subprocess.run(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], check=True)
    for name in selected:
        print(shutil.copytree(skills[name], target / name))
