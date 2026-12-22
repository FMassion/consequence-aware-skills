#!/usr/bin/env python3
"""Baut aus dem Repository drei installierbare Skill-Ordner und je eine ZIP-Datei.

Warum ein Build?
----------------
Gemeinsame Dateien (Grundlagen, Fachgebietsprofile, Arbeitsablauf, Vorlagen, Lizenz)
liegen im Repository nur einmal, unter ``shared/`` und im Wurzelordner. Ein
installierter Skill muss aber in sich vollständig sein. Dieses Skript kopiert deshalb
jeden Ordner aus ``skills/`` nach ``build/<skill>/`` und fügt die gemeinsamen Dateien
ein. So gibt es keine Kopien, die an zwei Stellen bearbeitet werden könnten.

Ergebnis
--------
    build/<skill>/                        installierbarer Skill-Ordner
        SKILL.md, scripts/, assets/ …     aus skills/<skill>/
        references/foundations.md         aus shared/
        references/domain-profiles.md     aus shared/
        references/multimedia.md          aus shared/
        references/workflow.md            aus shared/
        assets/templates/*.md             aus shared/templates/
        LICENSE                           aus dem Wurzelordner
    build/<skill>.zip                     dieselben Dateien, ein Ordner je ZIP

Nicht in die Pakete kommen Entwicklungsdateien: ``evals/``, ``README.md`` des
Skill-Ordners, Caches. ``build/`` wird nicht versioniert; die ZIP-Dateien werden
bei einer Veröffentlichung als Release-Dateien bereitgestellt.

Aufruf
------
    python scripts/build_skills.py            # baut nach build/
    python scripts/build_skills.py --out DIR  # baut nach DIR (leer oder früherer Build-Ordner)
"""
from __future__ import annotations

import argparse
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

#: Gemeinsame Dateien: Quelle im Repository → Ziel im Skill-Paket.
SHARED_FILES = {
    'shared/foundations.md': 'references/foundations.md',
    'shared/domain-profiles.md': 'references/domain-profiles.md',
    'shared/multimedia.md': 'references/multimedia.md',
    'shared/workflow.md': 'references/workflow.md',
    'LICENSE': 'LICENSE',
}
SHARED_TEMPLATE_DIR = 'shared/templates'
PACKAGE_TEMPLATE_DIR = 'assets/templates'

#: Teile, die nicht in ein Skill-Paket gehören.
EXCLUDED_DIRS = {'evals', '__pycache__', '.venv', '.pytest_cache'}
EXCLUDED_FILES = {'README.md', '.DS_Store'}
#: Markierungsdatei, damit nur ein früherer Build-Ordner geleert wird.
BUILD_MARKER = '.build-output'


def skill_folders() -> list[Path]:
    """Alle Ordner unter skills/, die eine SKILL.md enthalten."""
    return sorted(p.parent for p in (ROOT / 'skills').glob('*/SKILL.md'))


def build_skill(skill: Path, out: Path) -> Path:
    """Baut einen Skill-Ordner in ``out`` und gibt dessen Pfad zurück."""
    target = out / skill.name
    for path in sorted(skill.rglob('*')):
        rel = path.relative_to(skill)
        if not path.is_file() or EXCLUDED_DIRS & set(rel.parts) or path.name in EXCLUDED_FILES:
            continue
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target / rel)
    for source, dest in SHARED_FILES.items():
        if (target / dest).exists():
            raise SystemExit(f'{skill.name}/{dest} exists in the skill folder; edit {source} instead.')
        (target / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / source, target / dest)
    for template in sorted((ROOT / SHARED_TEMPLATE_DIR).glob('*.md')):
        dest = target / PACKAGE_TEMPLATE_DIR / template.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(template, dest)
    return target


def write_zip(folder: Path) -> Path:
    """Packt einen gebauten Skill-Ordner in eine ZIP-Datei mit genau einem Wurzelordner."""
    archive = folder.with_suffix('.zip')
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(folder.rglob('*')):
            if path.is_file():
                zf.write(path, path.relative_to(folder.parent).as_posix())
    return archive


def build(out: Path) -> list[Path]:
    """Leert ``out``, baut alle Skills hinein und gibt die Liste der ZIP-Dateien zurück."""
    if out == ROOT or out in ROOT.parents:
        raise SystemExit(f'Refusing to build into {out}.')
    if out.exists() and any(out.iterdir()) and not (out / BUILD_MARKER).exists():
        raise SystemExit(f'Refusing to clear {out}: it is not empty and was not created by this script.')
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / BUILD_MARKER).write_text('Created by scripts/build_skills.py; safe to delete.\n', encoding='utf-8')
    return [write_zip(build_skill(skill, out)) for skill in skill_folders()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--out', type=Path, default=ROOT / 'build', help='Zielordner (Standard: build/)')
    args = parser.parse_args()
    for archive in build(args.out.resolve()):
        print(archive)


if __name__ == '__main__':
    main()
