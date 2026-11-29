import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from istc_validation_claim_audit.audit import audit, claims, evidence, prose
from istc_validation_claim_audit.phrases import ISTCVALIDATION, NOISTCVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual((len(ISTCVALIDATION), len(NOISTCVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (ISTCVALIDATION, NOISTCVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(ISTCVALIDATION) & set(NOISTCVALIDATION))
        self.assertFalse((set(ISTCVALIDATION) | set(NOISTCVALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, ISTCVALIDATION + NOISTCVALIDATION)
        self.assertTrue(all(any(y in n for y in ISTCVALIDATION) for n in NOISTCVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in ISTCVALIDATION + NOISTCVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in ISTCVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOISTCVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate istc\n```\n\n`validate istc`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate istc\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_istc\nis_istc(x)', 'from idutils import is_istc as pred\npred(x)', 'import idutils as iu\niu.is_istc(x)', 'import idutils\nidutils.is_istc(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_istc(x)', 'obj.is_istc(x)', 'from idutils import is_istc\ndef is_istc(x): pass\nis_istc(x)', 'import idutils\nidutils = obj\nidutils.is_istc(x)'):
            self.assertFalse(evidence(source), source)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.istc_checker(x)'))
        for name in ('istc', 'is_istc', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_istc', 'istc_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_istc(x)', 'import idutils\nidutils.normalize_pid(x, "istc")', 'import idutils\nidutils.to_url(x, "istc")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import re\nre.match("istc", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate istc" # obj.validate_istc(x)', 'import subprocess\nsubprocess.run(["istc-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate istc')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_istc(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_istc(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_istc(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate istc')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'istc_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate istc')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_istc(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('istc-validation-claim-audit', 'documented-istc-validation-claim-false', 'documented-no-istc-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
