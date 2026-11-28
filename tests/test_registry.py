import json
import shutil
import tempfile
import unittest
from pathlib import Path
from tools.validate_registry import ROOT, validate


class RegistryTests(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(validate()['status'], 'PASS')
        self.assertEqual(validate()['claims'], 14)

    def mutate(self, file, transform):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'candidate'
            shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            path = dest / file
            obj = json.loads(path.read_text())
            transform(obj)
            path.write_text(json.dumps(obj))
            with self.assertRaises((ValueError, KeyError)):
                validate(dest)

    def test_duplicate_claim(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'].append(o['claims'][0]))

    def test_broken_experiment(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(experiment_id='missing'))

    def test_invalid_status(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(status='PROVEN_SUPERIOR'))

    def test_false_reproduction(self):
        self.mutate('EXPERIMENT_REGISTRY.json', lambda o: o['experiments'][0].update(independent_reproduction=True))

    def test_path_traversal(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(document='../private/secret'))

    def test_invalid_smoke(self):
        self.mutate('results/compatibility_audit.json', lambda o: o.update(shared_prefix_max_abs=0.1))

    def test_wrong_id_type(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(id='TER-AG01-E001'))

    def test_wrong_agent(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(agent='AG02'))

    def test_evidence_mismatch(self):
        self.mutate('EXPERIMENT_REGISTRY.json', lambda o: o['experiments'][0]['source_evidence'].update(sha256='a'*64))

    def test_external_replication_claim(self):
        self.mutate('EXPERIMENT_REGISTRY.json', lambda o: o['experiments'][0].update(external_independent_replication=True))

    def test_fake_release_clearance(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(owner_approval=False))

    def test_duplicate_variant(self):
        self.mutate('results/compatibility_audit.json', lambda o: o['variants'].__setitem__(1,o['variants'][0]))

    def test_fake_benchmark_median(self):
        self.mutate('results/round2_audit.json', lambda o: o['isolated_attention_benchmark'][0].update(median_ms=0.01))

    def test_fake_pass_counts(self):
        self.mutate('results/round2_audit.json', lambda o: o['original_code']['cache_boundary'].update(PASS=3,FAIL=0))

    def test_digest_mismatch(self):
        self.mutate('EXPERIMENT_REGISTRY.json', lambda o: o['experiments'][0]['historical_source_sha256'].__setitem__(0,'a'*64))

    def test_nonfinite_metric(self):
        self.mutate('results/compatibility_audit.json', lambda o: o.update(shared_prefix_max_abs=float('nan')))

    def test_absolute_path(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][0].update(document=str(ROOT/'README.md')))

    def test_hide_known_counterexample(self):
        self.mutate('results/round2_audit.json', lambda o: o['mathematical_reference']['groups']['extreme_negative_logits'].update(PASS=5,FAIL=0))

    def test_duplicate_json_key(self):
        from tools.validate_registry import strict_json
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.json'
            p.write_text('{"status":"FAIL","status":"PASS"}')
            with self.assertRaises(ValueError):
                strict_json(p)

    def test_false_codec_summary(self):
        self.mutate('results/round2_audit.json',lambda o:o['additional_workstreams']['AG06']['new_synthetic_groups']['lz_roundtrip'].update(PASS=97))

    def test_fake_independent_reproduction_status(self):
        self.mutate('CLAIMS_REGISTRY.json', lambda o: o['claims'][10].update(status='INDEPENDENTLY_REPRODUCED'))

    def test_fake_granted_license(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(license_granted=False))

    def test_unapproved_license_selection(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(license_approved=False))

    def test_fake_license_scope(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(original_source_included=True))

    def test_wrong_license_digest(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(license_text_sha256='0'*64))

    def test_historical_map_labels(self):
        archive = json.loads((ROOT/'CLAIMS_REGISTRY.json').read_text())
        labels = {row['id']:row['status'] for row in archive['claims']}
        for line in (ROOT/'RESEARCH_MAP.md').read_text().splitlines():
            if line.startswith('| [TER-'):
                claim = line.split(']')[0].removeprefix('| [')
                self.assertEqual(line.split('|')[-2].strip(), labels[claim])

    def test_negative_status_matches_claim(self):
        # Each prior same-auditor finding must reject an external replication label.
        for negative_id in ('TER-AG10-N002', 'TER-AG10-N003', 'TER-AG09-N004'):
            with self.subTest(negative_id=negative_id):
                self.mutate('NEGATIVE_RESULTS.json', lambda o: next(
                    row for row in o['negative_results'] if row['id']==negative_id
                ).update(status='INDEPENDENTLY_REPRODUCED'))

    def test_negative_status_mismatch(self):
        self.mutate('NEGATIVE_RESULTS.json', lambda o: o['negative_results'][0].update(status='INCONCLUSIVE'))

    def test_missing_rights_attestation(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(owner_rights_attested=False))

    def test_unapproved_attribution(self):
        self.mutate('legal/PUBLICATION_CLEARANCE.json', lambda o: o.update(attribution='unapproved'))
