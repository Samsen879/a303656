"""Negative controls for the finite edit policy."""
import hashlib
import json
import unittest
from unittest.mock import patch

import rerun

class ExactEdits(unittest.TestCase):
    def setUp(self):
        self.data = b''.join(json.dumps(r).encode()+b'\n' for r in (
            {"pr":1,"depends_on_prs":[1803],"verification":"retained"},
            {"pr":1819,"depends_on_prs":[1803,1810,1814],"status":"SPINE_CANDIDATE"},
            {"pr":2773,"depends_on_prs":[2765],"verification":"retained"},
            {"pr":3661,"depends_on_prs":[3653,3656],"status":"SPINE_CANDIDATE"},
        ))
        self.lock = patch.object(rerun,"ORIGINAL_LEDGER",hashlib.sha256(self.data).hexdigest())
    def test_positive_keeps_other_pr_edge_and_row_fields(self):
        with self.lock:
            result,before=rerun.derive(self.data,rerun.EXACT_CHANGES)
        r={row["pr"]:row for row in map(json.loads,result.splitlines())}
        self.assertEqual(r[1],before[1])
        self.assertTrue(result.startswith(self.data.splitlines()[0]+b'\n'))
        for n,deps in [(1819,[1810,1814]),(2773,[]),(3661,[3653])]:
            self.assertEqual(r[n],before[n] | {"depends_on_prs":deps})
    def test_missing_edge_policy(self):
        with self.lock, self.assertRaisesRegex(ValueError,"unexpected change set"):
            rerun.derive(self.data,{k:v for k,v in rerun.EXACT_CHANGES.items() if k[0]!=1819})
    def test_additional_edge_policy(self):
        with self.lock, self.assertRaisesRegex(ValueError,"unexpected change set"):
            rerun.derive(self.data,rerun.EXACT_CHANGES|{(1819,1814):"METHOD_PROVENANCE"})
    def test_input_bytes_changed(self):
        with self.lock, self.assertRaisesRegex(ValueError,"wrong original ledger bytes"):
            rerun.derive(self.data+b' ',rerun.EXACT_CHANGES)

if __name__ == "__main__":
    unittest.main()
