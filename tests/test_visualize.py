from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.visualize import ROOT, parse, render


DEMO = (ROOT / 'examples/PROBE-demo.md').read_text(encoding='utf-8')


class HistoryTests(unittest.TestCase):
    def test_example(self):
        page = render(DEMO).split('<section class="selection')[0]
        self.assertEqual(page.count('class="record"'), 10)
        self.assertEqual(page.count('class="trial"'), 9)
        self.assertEqual(page.count('class="badge">1 Open'), 4)
        self.assertIn('<dt>Open</dt><dd>2</dd>', page)
        self.assertIn('<code>abc1234</code>', page)
        self.assertEqual(page.count('atmosphere/radiation.f90'), 1)
        self.assertIn('ocean/communication.f90', page)
        self.assertNotIn('<script', page)

    def test_profile_and_priority_views(self):
        tree, proposed, decisions, execution = render(DEMO).split('<section class="selection')
        self.assertIn('class="user-closed">Closed by user', tree)
        self.assertIn('class="proposed">2 Proposed', tree)
        self.assertIn('01:00</strong><span>(60.0%)', tree)
        self.assertIn('0.44 s</strong><span>(22.0%)', tree)
        self.assertIn('Runtime (% of total)', tree)
        self.assertIn('Branch runtime (% of total)', proposed)
        self.assertIn('Ocean › Horizontal dynamics › Geometry reconstruction', proposed)
        self.assertIn('Effort · Medium', proposed)
        self.assertIn('Effort · Low', proposed)
        self.assertNotIn('Effort ·', decisions)
        self.assertIn('>O3</a>', decisions)
        self.assertIn('v3"', execution)
        self.assertIn('Execution profile', execution)
        self.assertIn('execution:Coupled:Ocean', execution)
        self.assertNotIn('class="trialid"', execution.split('<aside>')[0])
        self.assertNotIn('>O3</a>', proposed)
        swapped = DEMO.replace('1 | O4', '3 | O4')
        ranked = render(swapped).split('<section class="selection')[1]
        self.assertLess(ranked.index('>O5</a>'), ranked.index('>O4</a>'))

    def test_execution_without_trials(self):
        text = """# Model
## Runtime profiles
| Profile | Interval | Seconds | Context |
|---|---|---|---|
| Current | per step | 10 | Wall time |

| Profile | Branch | Seconds |
|---|---|---|
| Current | Solver | 10 |
| Current | Solver > Flux | 6 |

| Profile | Overlap | Seconds |
|---|---|---|
| Current | MPI & I/O | 4 |
"""
        tree, execution = render(text).split('<aside>')[0].split('<section class="selection')
        self.assertNotIn("MPI &amp; I/O", tree)
        self.assertIn('v1"', execution)
        self.assertIn('Overlapping work', execution)
        self.assertIn('MPI &amp; I/O', execution)
        self.assertIn('(40.0%)', execution)
        self.assertNotIn('Other work', execution)
        with self.assertRaises(ValueError):
            render(text.replace("MPI & I/O", "Solver"))

    def test_invalid_profile_or_priority(self):
        for bad in ('NaN', 'inf', '-1', '101', 'bad'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                render(DEMO.replace('Ocean | 60 |', f'Ocean | {bad} |'))
        for bad in (DEMO.replace('1 | O4', '2 | O4'),
                    DEMO.replace('| Coupled | per model day | 100', '| Coupled | per model day | 0'),
                    DEMO.replace('| Local | Ocean |', '| Unknown | Ocean |'),
                    DEMO.replace('Ocean > Vertical mixing | mix_column', 'Sea ice > Mixing | mix_column')):
            with self.assertRaises(ValueError):
                render(bad)

    def test_offline_brand(self):
        page = render(DEMO)
        brand = page.split('<div class="brand">')[1].split('</a>')[0]
        self.assertIn('href="https://github.com/kaushalgianchandani/probe"', brand)
        self.assertIn('rel="noopener noreferrer"', brand)
        self.assertIn('<svg', brand)
        self.assertIn('<strong>PROBE</strong>', brand)
        self.assertNotIn('<script', page)
        self.assertNotIn('src="https:', page)

    def test_no_profile_or_proposals(self):
        page = render("""# Ocean
## Inventory
| ID | Status | Branch |
|---|---|---|
| X | Open | Transport |
""")
        self.assertNotIn('Runtime (% of total)', page)
        self.assertNotIn('Proposed investigations', page)
        self.assertIn('Open decisions', page)
        self.assertIn('id="view1"', page)

    def test_readme_links_to_demo_and_diagrams(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in ("examples/PROBE-demo.md", "assets/probe.svg", "assets/profiling-tree.svg"):
            self.assertIn(f"({path})", readme)
            self.assertTrue((ROOT / path).is_file())

    def test_inline_reasons_and_links(self):
        page = render(DEMO).split('<aside>')[0]
        self.assertNotIn('<a class="record"', page)
        self.assertEqual(page.count('href="#L'), page.count('<a class="trialid"'))
        for outcome in ('Open', 'Rejected', 'Unclear', 'Deferred', 'Uninvestigated'):
            self.assertRegex(page, f'>{outcome}</span>.*?</summary><div class="result"><p>[^<]+')
        self.assertNotIn('No reason recorded', page)

    def test_compact_key_and_legacy_labels(self):
        text = """## Inventory
| ID | Status | Branch |
|---|---|---|
| A | Aside | Heat |
| B | Screen | Heat |
| C | Pass | Heat |
| D | an <old> label | Heat |
| E | Hold | Heat |
| F | Inconclusive | Heat |
| G | Staged | Heat |
"""
        _, rows = parse(text)
        self.assertEqual([x.status for x in rows], [
            'Deferred', 'Recorded', 'Recorded', 'Recorded', 'Deferred', 'Unclear', 'Staged'])
        page = render(text).split('<aside>')[0]
        key = page.split('id="decision-key"')[1].split('</dl>')[0]
        self.assertEqual(key.count('<dt'), 5)
        for label in ('Open', 'Accepted', 'Rejected', 'Unclear', 'Deferred'):
            self.assertIn(f'>{label}</dt>', key)
        self.assertIn('Initial test.', page)
        self.assertIn('an &lt;old&gt; label', page)
        self.assertNotIn('>Aside<', page)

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
        self.assertEqual(len(rows), 9)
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
