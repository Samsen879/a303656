import hashlib
import unittest
from strict_amended import BASE, LEDGER, decide

def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()

P,T = "a"*40,"b"*40
W="spine #1 depends on SUPPORTING #2 (promote or justify in notes)"
U="spine #1 depends on SUPPORTING #3 (promote or justify in notes)"
S={P:b"used proved lemma\n",T:b"proved lemma in domain D\n"}
L={1:{"status":"SPINE_CANDIDATE","depends_on_prs":[2],"head_sha":P},
   2:{"status":"SUPPORTING","depends_on_prs":[],"head_sha":T}}
def rec():
    return {"parent":1,"target":2,"verdict":"LOAD_BEARING","scope":"Same fixed domain D",
            "parent_source":{"ref":P,"path":"P.md","line":1,"quote":"used proved lemma","blob":blob(S[P])},
            "target_source":{"ref":T,"path":"T.md","line":1,"quote":"proved lemma in domain D","blob":blob(S[T])}}
def manifest(edges):
    return {"schema":1,"integration":BASE,"ledger_sha256":LEDGER,"edges":edges}
def check(warnings,edges,errors=(),override=None):
    r={"errors":list(errors),"warnings":warnings,"summary":{"errors":len(errors),"warnings":len(warnings)}}
    return decide(r,int(bool(warnings or errors)),override if override is not None else manifest(edges),L,lambda ref,path:S[ref])
class StrictTests(unittest.TestCase):
    def test_only_accepted_edge(self):
        self.assertEqual(check([W],[rec()])["amended_exit"],0)
    def test_boolean_schema_is_not_integer_one(self):
        malformed = manifest([rec()]) | {"schema": True}
        with self.assertRaisesRegex(ValueError, "approved snapshot"):
            check([W], [], override=malformed)
    def test_malformed_report_blocks(self):
        r = {"errors": [], "warnings": [W], "summary": {"errors": 0, "warnings": True}}
        with self.assertRaisesRegex(ValueError, "invalid frozen diagnostic count"):
            decide(r, 1, manifest([rec()]), L, lambda ref,path:S[ref])
    def test_missing_review(self):
        self.assertEqual(check([W],[])["amended_exit"],1)
    def test_new_warning(self):
        self.assertEqual(check([W,U],[rec()])["blocking_warnings"],[U])
    def test_quote_warning(self):
        self.assertEqual(check([W,"quote not on exact line"],[rec()])["amended_exit"],1)
    def test_original_error(self):
        self.assertEqual(check([W],[rec()],["dependency cycle"])["amended_exit"],1)
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,"duplicate"):
            check([W],[rec(),rec()])
    def test_stale(self):
        with self.assertRaisesRegex(ValueError,"stale"):
            check([],[rec()])
    def test_pin_changed(self):
        e=rec()
        e["target_source"]["ref"]="c"*40
        with self.assertRaisesRegex(ValueError,"ref"):
            check([W],[e])
    def test_ledger_changed(self):
        m=manifest([rec()])
        m["ledger_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"snapshot"):
            check([W],[],override=m)
    def test_quote_changed(self):
        e=rec()
        e["parent_source"]["quote"]="mentioned lemma"
        with self.assertRaisesRegex(ValueError,"quote mismatch"):
            check([W],[e])
    def test_source_unavailable(self):
        e=rec()
        with self.assertRaisesRegex(ValueError,"historical source unavailable"):
            decide({"errors":[],"warnings":[W],"summary":{"errors":0,"warnings":1}},1,manifest([e]),L,
                   lambda *_: (_ for _ in ()).throw(ValueError("historical source unavailable")))
if __name__ == "__main__":
    unittest.main()
