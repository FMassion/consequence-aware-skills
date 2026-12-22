"""Structural checks for the repository. They make no claim about the quality of model outputs."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent for p in (ROOT / 'skills').glob('*/SKILL.md'))
EXPECTED = {'knowledge-space-builder', 'consequence-aware-authoring', 'consequence-aware-translation'}
sys.path.insert(0, str(ROOT / 'scripts'))
from build_skills import SHARED_FILES, PACKAGE_TEMPLATE_DIR, SHARED_TEMPLATE_DIR, build  # noqa: E402

EXAMPLE = ROOT / 'examples/lab-hotplate'
KSB = ROOT / 'skills/knowledge-space-builder'

TEXT_SUFFIXES = {'.md', '.json', '.py', '.yml', '.yaml', '.txt', '.ttl', '.owl', '.tbx', '.csv', '.cff'}


def text_files():
    for path in ROOT.rglob('*'):
        if path.is_file() and path.suffix in TEXT_SUFFIXES and not {'.git', '.venv', 'dist', 'build'} & set(path.parts):
            yield path


def frontmatter(path):
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        raise AssertionError(f'{path} has no frontmatter')
    return yaml.safe_load(text.split('---', 2)[1]), text


def markdown_links(path):
    for dest in re.findall(r'\]\(([^)\s]+)\)', path.read_text(encoding='utf-8')):
        if '://' in dest or dest.startswith('#') or dest.startswith('mailto:'):
            continue
        yield dest


class RepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.build_dir = Path(cls._tmp.name) / 'build'
        cls.archives = build(cls.build_dir)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_skill_set(self):
        self.assertEqual({p.name for p in SKILLS}, EXPECTED)

    def test_frontmatter_follows_specification(self):
        for folder in SKILLS:
            with self.subTest(skill=folder.name):
                meta, text = frontmatter(folder / 'SKILL.md')
                name = meta['name']
                self.assertEqual(name, folder.name)
                self.assertRegex(name, r'^[a-z0-9]+(-[a-z0-9]+)*$')
                self.assertLessEqual(len(name), 64)
                self.assertTrue(0 < len(meta['description']) <= 1024)
                self.assertLessEqual(len(meta.get('compatibility', '')), 500)
                self.assertEqual(meta['license'], 'MIT')
                self.assertTrue(all(isinstance(k, str) and isinstance(v, str) for k, v in meta['metadata'].items()))
                self.assertLess(len(text.splitlines()), 500)
                self.assertLessEqual(set(meta), {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'})

    def test_versions_consistent(self):
        versions = {frontmatter(f / 'SKILL.md')[0]['metadata']['version'] for f in SKILLS}
        self.assertEqual(len(versions), 1)

    def test_relative_markdown_links_in_repository(self):
        """Links outside skills/ must resolve in the repository."""
        for path in ROOT.rglob('*.md'):
            if {'.git', '.venv', 'dist', 'build', 'skills'} & set(path.relative_to(ROOT).parts):
                continue
            for dest in markdown_links(path):
                with self.subTest(file=str(path.relative_to(ROOT)), target=dest):
                    self.assertTrue((path.parent / dest.split('#')[0]).exists())

    def test_relative_markdown_links_in_packages(self):
        """Links inside the skills must resolve in the built, self-contained packages."""
        for folder in SKILLS:
            for path in (self.build_dir / folder.name).rglob('*.md'):
                for dest in markdown_links(path):
                    with self.subTest(file=str(path.relative_to(self.build_dir)), target=dest):
                        self.assertTrue((path.parent / dest.split('#')[0]).exists())

    def test_no_copies_of_shared_files_in_skills(self):
        """Shared files exist only once (in shared/ or the root), never inside a skill folder."""
        for folder in SKILLS:
            for dest in SHARED_FILES.values():
                with self.subTest(skill=folder.name, file=dest):
                    self.assertFalse((folder / dest).exists())
            self.assertFalse((folder / PACKAGE_TEMPLATE_DIR).exists())

    def test_packages_complete(self):
        """Each package contains SKILL.md, all shared files and templates, and no development files."""
        templates = sorted(p.name for p in (ROOT / SHARED_TEMPLATE_DIR).glob('*.md'))
        self.assertEqual(len(self.archives), len(SKILLS))
        for folder in SKILLS:
            built = self.build_dir / folder.name
            with self.subTest(skill=folder.name):
                self.assertTrue((built / 'SKILL.md').is_file())
                for source, dest in SHARED_FILES.items():
                    self.assertEqual((built / dest).read_bytes(), (ROOT / source).read_bytes())
                self.assertEqual(sorted(p.name for p in (built / PACKAGE_TEMPLATE_DIR).glob('*.md')), templates)
                self.assertFalse((built / 'evals').exists())
            with zipfile.ZipFile(self.build_dir / f'{folder.name}.zip') as zf:
                roots = {name.split('/')[0] for name in zf.namelist()}
                self.assertEqual(roots, {folder.name})

    def test_skill_references_exist(self):
        """Every `references/...`, `assets/...` or `scripts/...` path named in SKILL.md exists in the package."""
        for folder in SKILLS:
            text = (folder / 'SKILL.md').read_text(encoding='utf-8')
            for ref in re.findall(r'`((?:references|assets|scripts)/[^`\s]+)`', text):
                with self.subTest(skill=folder.name, ref=ref):
                    self.assertTrue((self.build_dir / folder.name / ref).exists())

    def test_schema_and_examples(self):
        schema = json.loads((KSB / 'assets/knowledge.schema.json').read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        data = json.loads((EXAMPLE / '2-knowledge-space/knowledge.json').read_text(encoding='utf-8'))
        Draft202012Validator(schema).validate(data)

    def test_example_exports_up_to_date(self):
        """examples/lab-hotplate/3-exports must equal a fresh export of 2-knowledge-space/knowledge.json."""
        from rdflib import Graph
        from rdflib.compare import isomorphic
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'out'
            subprocess.run([sys.executable, str(KSB / 'scripts/export.py'), str(EXAMPLE / '2-knowledge-space/knowledge.json'),
                            '--mode', 'both', '--out', str(out)], check=True, capture_output=True)
            committed = EXAMPLE / '3-exports'
            self.assertEqual(sorted(p.name for p in out.iterdir()), sorted(p.name for p in committed.iterdir()))
            for name in ('claims.ttl', 'concepts.ttl', 'ontology.ttl', 'ontology.owl'):
                with self.subTest(file=name):
                    fmt = 'xml' if name.endswith('.owl') else 'turtle'
                    self.assertTrue(isomorphic(Graph().parse(out / name, format=fmt), Graph().parse(committed / name, format=fmt)),
                                    'Regenerate examples/lab-hotplate/3-exports')
            for name in ('terminology.tbx', 'review.csv', 'export-report.json'):
                with self.subTest(file=name):
                    self.assertEqual((out / name).read_bytes(), (committed / name).read_bytes(),
                                     'Regenerate examples/lab-hotplate/3-exports')

    def test_evals(self):
        for folder in SKILLS:
            with self.subTest(skill=folder.name):
                suite = json.loads((folder / 'evals/evals.json').read_text(encoding='utf-8'))
                self.assertEqual(suite['skill_name'], folder.name)
                ids = [case['id'] for case in suite['evals']]
                self.assertEqual(len(ids), len(set(ids)))
                for case in suite['evals']:
                    self.assertTrue(case['prompt'] and case['expected_output'])
                    self.assertTrue(case.get('assertions'))
                    for name in case['files']:
                        self.assertTrue((folder / name).resolve().is_file(), name)

    def test_no_private_traces(self):
        patterns = [r'/Users/', r'C:\\Users', r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', r'Meine Ablage']
        for path in text_files():
            text = path.read_text(encoding='utf-8', errors='ignore')
            for pattern in patterns:
                with self.subTest(file=str(path.relative_to(ROOT)), pattern=pattern):
                    if path.name == 'test_repository.py':
                        continue
                    hits = [m for m in re.findall(pattern, text) if m != 'noreply@github.com']
                    self.assertFalse(hits)


if __name__ == '__main__':
    unittest.main()
