import json
from pathlib import Path
import unittest
from examples.reference_checks import run


class PublicReferenceTests(unittest.TestCase):
    def test_public_mathematical_checks(self):
        actual = run()
        stored = json.loads((Path(__file__).resolve().parents[1]/'results/public_reference_checks.json').read_text())
        self.assertEqual(actual['status'], 'PASS')
        self.assertEqual(stored['status'], 'PASS')
        self.assertEqual(actual['kind'], stored['kind'])
        self.assertEqual(actual['schema_version'], stored['schema_version'])
        self.assertEqual(actual['total_cases'], stored['total_cases'])
        self.assertEqual(actual['seed'], stored['seed'])
        for fresh, archived in zip(actual['checks'], stored['checks'], strict=True):
            self.assertEqual(fresh['id'], archived['id'])
            self.assertEqual(fresh['cases'], archived['cases'])
            self.assertEqual(fresh['scope'], archived['scope'])
            self.assertEqual(fresh.get('related_claim'), archived.get('related_claim'))
            self.assertEqual(fresh.get('related_claims'), archived.get('related_claims'))
            if 'max_absolute_error' in fresh:
                self.assertLessEqual(fresh['max_absolute_error'], 2e-12)
                self.assertLessEqual(archived['max_absolute_error'], 2e-12)
