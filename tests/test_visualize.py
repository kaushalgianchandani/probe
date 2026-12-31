from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.visualize import ROOT, parse, render


DEMO = (ROOT / 'examples/PROBE-demo.md').read_text(encoding='utf-8')


class HistoryTests(unittest.TestCase):
    def test_example(self):
        page = render(DEMO).split('<aside>')[0]
        self.assertEqual(page.count('class="record"'), 7)
        self.assertEqual(page.count('class="trial"'), 6)
        self.assertEqual(page.count('class="badge">1 Open'), 4)
        self.assertIn('<dt>Open</dt><dd>2</dd>', page)
        self.assertIn('<code>abc1234</code>', page)
        self.assertEqual(page.count('atmosphere/radiation.f90'), 1)
        self.assertIn('ocean/communication.f90', page)
        self.assertNotIn('<script', page)

    def test_inline_reasons_and_links(self):
        page = render(DEMO).split('<aside>')[0]
        self.assertNotIn('<a class="record"', page)
        self.assertEqual(page.count('href="#L'), page.count('<a class="trialid"'))
        for outcome in ('Open', 'Rejected', 'Unclear', 'Deferred', 'Uninvestigated'):
            self.assertRegex(page, f'>{outcome}</span>.*?</summary><div class="result"><p>[^<]+')
        self.assertNotIn('No reason recorded', page)

    def test_legacy_index(self):
        text = """## Branch index
### 1. Ocean > Mixing · 1 Open
| ID | Decision or scope | Operation | Evidence |
|---|---|---|---|
| X | Open | Solve | [record](#details-abcdef123) |
| Y | Accepted | Read | [record](#details-abcdef123) · `0123456` |
## Details abcdef123"""
        _, (x, y) = parse(text)
        self.assertEqual((x.commit, y.commit, x.line), ('', '0123456', 7))
        self.assertIn('No reason recorded', render(text))

    def test_escape_and_ignore_fenced_tables(self):
        page = render('~~~\n' + DEMO + '~~~\n' + DEMO.replace('soil_heat', r'<script>x\|y</script>'))
        self.assertIn('&lt;script&gt;x|y&lt;/script&gt;', page)
        self.assertNotIn('<script>', page)

    def test_shared_id(self):
        text = DEMO.replace('| O1 |', '| O3 |')
        _, rows = parse(text)
        self.assertEqual(len(rows), 6)
        target = next(x for x in rows if x.id == 'O3')
        self.assertEqual(target.status, 'Open')
        self.assertIn('Five pairs', text.splitlines()[target.line - 1])

    def test_invalid_logs(self):
        for bad in ('# Empty', DEMO.replace('| A2 |', '| A1 |'), DEMO.replace('L1', 'L|1')):
            with self.assertRaises(ValueError):
                parse(bad)

    def test_safe_output(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / 'PROBE_LOG.md'
            log.write_text(DEMO)
            output = log.with_suffix('.html')
            cmd = [sys.executable, ROOT / 'scripts/visualize.py', log]
            for _ in range(2):
                subprocess.run(cmd, check=True, capture_output=True)
                self.assertEqual(output.read_text(), render(DEMO))
            output.write_text('Unrelated')
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(output.read_text(), 'Unrelated')
            output.unlink()
            output.symlink_to(log)
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(log.read_text(), DEMO)
