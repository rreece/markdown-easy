import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Markdown2BibTest(unittest.TestCase):
    def test_invalid_line_is_reported_alongside_valid_book(self):
        script = Path(__file__).resolve().parents[1] / 'scripts' / 'markdown2bib.py'
        with tempfile.TemporaryDirectory(dir='.') as directory:
            root = Path(directory)
            (root / 'refs.txt').write_text(
                'Missing year\n'
                'Plato. (2000). *The Republic*. Cambridge University Press.\n'
            )
            result = subprocess.run(
                [sys.executable, '-I', '-B', '-S', str(script), '--out=refs.bib', 'refs.txt'],
                cwd=root, capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            bib = (root / 'refs.bib').read_text()
            self.assertIn('@book{Plato_2000_The_Republic,', bib)
            self.assertIn('Missing year\nPARSING ERROR', bib)
            self.assertIn('ERRORS: 1\nMissing year', (root / 'refs.log').read_text())


if __name__ == '__main__':
    unittest.main()
