import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / '.github/workflows/documents.yml').read_text()
CHANGELOG = '# Changelog\n\n## [Unreleased]\n\n### Added\n- Nobody has this yet\n\n## [1.0.0] - 2027-01-01\n\n### Added\n- Out\n'


class DocumentsTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.here = Path(directory.name) / 'here'
        self.source = Path(directory.name) / 'source'
        for folder in ('here/scripts', 'here/.github', 'here/docs', 'source/public/.github', 'source/apps/site/public'):
            (Path(directory.name) / folder).mkdir(parents=True)
        shutil.copy(ROOT / 'scripts/documents.sh', self.here / 'scripts/documents.sh')
        (self.source / 'CHANGELOG.md').write_text(CHANGELOG)
        (self.source / 'apps/site/public/vect-app.webp').write_text('picture')
        self.write('README.md', 'Vect')

    def write(self, name, text):
        path = self.source / 'public' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def bring(self, *arguments):
        return subprocess.run(
            ['bash', str(self.here / 'scripts/documents.sh'), *(arguments or ('--from', str(self.source)))],
            capture_output=True, text=True, timeout=10,
        )

    def test_brings_the_documents_and_the_versions_that_are_out(self):
        self.write('.github/ISSUE_TEMPLATE/bug.yml', 'form')
        result = self.bring()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.here / 'README.md').read_text(), 'Vect')
        self.assertEqual((self.here / '.github/ISSUE_TEMPLATE/bug.yml').read_text(), 'form')
        self.assertEqual((self.here / 'docs/vect-app.webp').read_text(), 'picture')
        changelog = (self.here / 'CHANGELOG.md').read_text()
        self.assertNotIn('Nobody has this yet', changelog)
        self.assertIn('## [1.0.0] - 2027-01-01\n\n### Added\n- Out\n', changelog)

    def test_takes_away_what_the_source_dropped_and_nothing_else(self):
        self.write('examples/old.json', '{}')
        (self.here / 'LICENSE.md').write_text('its own')
        self.assertEqual(self.bring().returncode, 0)
        (self.source / 'public/examples/old.json').unlink()
        self.assertEqual(self.bring().returncode, 0)
        self.assertFalse((self.here / 'examples/old.json').exists())
        self.assertEqual((self.here / 'LICENSE.md').read_text(), 'its own')
        self.assertTrue((self.here / 'scripts/documents.sh').exists())

    def test_leaves_everything_when_there_is_nothing_to_bring(self):
        self.assertEqual(self.bring().returncode, 0)
        (self.source / 'public/README.md').unlink()
        self.assertNotEqual(self.bring().returncode, 0)
        self.assertEqual((self.here / 'README.md').read_text(), 'Vect')

    def test_takes_no_ref_that_is_not_one(self):
        for ref in ('', '--help', '-x', 'main;ls', 'main ls', '$(ls)', '/main'):
            with self.subTest(ref=ref):
                self.assertNotEqual(self.bring(ref).returncode, 0)

    def test_the_workflow_hands_expressions_over_as_data(self):
        allowed = re.compile(r'^ {10}(SOURCE_REF|GH_TOKEN): \$\{\{ [^}]+ \}\}$')
        for line in WORKFLOW.splitlines():
            if '${{' in line:
                self.assertRegex(line, allowed)


if __name__ == '__main__':
    unittest.main()
