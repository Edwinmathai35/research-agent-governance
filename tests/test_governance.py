import copy
import json
from pathlib import Path
import unittest
import governance as g

def task():
    return {"task_id":"SYNTH-001","agent_id":"SA","objective_id":"SYNTHETIC-ONLY","objective_ref":"fabricated training fixture v1, not a real research source",
    "approved_question":"Synthetic fixture only: compare two mock groups","description":"Demonstrate validator on mock records", "mode":"synthetic_analysis",
    "inputs":[{"reference":"Synthetic generated fixture","version":"v1","access_status":"authorized"}],
    "scope_limits":["No actual research data or scientific claims"],"acceptance_tests":[{"id":"A1","criterion":"Fixture structure valid"}],
    "deliverable":"Synthetic test result","owner":"SA test fixture","deadline":"2026-12-29","approval_reference":"not_required_for_desk_proposal",
    "synthetic_data":True,"requires_human_acceptance":False}

def result(t=None):
    t=t or task()
    return {"task_id":"SYNTH-001","agent_id":"SA","objective_id":"SYNTHETIC-ONLY","objective_ref":t["objective_ref"],"approved_question":t["approved_question"],"task_fingerprint":g.fingerprint(t),"status":"accepted","scope_summary":"Synthetic validator fixture only","synthetic_data":True,
    "artifacts":[{"reference":"Mock artifact, not actual evidence","version":"v1"}],
    "acceptance_tests":[{"id":"A1","outcome":"pass","evidence":"Simulated record for unit testing"}],
    "method_decisions":[],"method_decisions_na_reason":"No actual scientific analysis performed in fixture",
    "claims":[],"claims_na_reason":"No substantive scientific claims in fixture",
    "anti_drift_checks":[{"id":i,"outcome":"pass","evidence":"Synthetic test placeholder evidence"} for i in range(1,7)],
    "issues":[],"independent_review":{"record_ref":"mock review for unit test only","reviewer_id":"IR","identity":"synthetic reviewer","date":"2026-12-29","disposition":"pass","coverage":"Synthetic fixture only","independence_confirmed":True},
    "human_acceptance":None,"next_action":"No real research action; fixture only"}

class TestGovernance(unittest.TestCase):
    def test_nine_valid_profiles(self):
        self.assertEqual(len(g.REGISTRY),9)
        for code,r in g.REGISTRY.items():
            self.assertTrue((g.ROOT/r["profile"]).is_file())
            self.assertIn(code,(g.ROOT/r["profile"]).read_text())
    def test_valid_fixture(self):
        self.assertEqual(g.check_task(task()),[])
        self.assertEqual(g.check_result(task(),result()),[])
        self.assertIn("Statistical Analysis",g.prompt(task()))
    def test_template_rejects_placeholders(self):
        self.assertTrue(g.check_task(json.loads((g.ROOT/"templates/task.json").read_text())))
    def test_scope_drift_blocks(self):
        r=result(); r["objective_id"]="OTHER"
        self.assertTrue(g.check_result(task(),r))
    def test_analysis_needs_approval(self):
        t=task();t["mode"]="approved_real_analysis";t["synthetic_data"]=False
        self.assertTrue(g.check_task(t))
    def test_missing_rationale_blocks(self):
        r=result();r["method_decisions_na_reason"]=""
        self.assertTrue(g.check_result(task(),r))
    def test_unverified_claim_blocks_acceptance(self):
        r=result();r["claims"]=[{"claim_id":"C1","exact_claim":"Mock claim","objective_link":"synthetic","source_or_result_ref":"mock source","source_version":"v1","source_locator":"mock page 1","qualification":"mock qualification","support_level":"direct","verification_status":"unverified","access_status":"full_text_checked"}]
        self.assertTrue(g.check_result(task(),r))
    def test_missing_integrity_check(self):
        r=result();r["anti_drift_checks"].pop()
        self.assertTrue(g.check_result(task(),r))
    def test_unpassed_test_blocks(self):
        r=result();r["acceptance_tests"][0]["outcome"]="fail"
        self.assertTrue(g.check_result(task(),r))
    def test_self_review_blocks(self):
        t=task();t["agent_id"]="IR";r=result(t);r["agent_id"]="IR"
        self.assertTrue(g.check_result(t,r))
    def test_human_acceptance_required(self):
        t=task();t["requires_human_acceptance"]=True
        self.assertTrue(g.check_result(t,result(t)))
    def test_unauthorized_input_blocks(self):
        t=task();t["inputs"][0]["access_status"]="unverified"
        self.assertTrue(g.check_task(t))
    def test_blocked_issue_required(self):
        r=result();r["status"]="blocked"
        self.assertTrue(g.check_result(task(),r))
    def test_bootstrap_mode_and_no_scientific_claims(self):
        t=task();t.update(agent_id="RD",mode="source_reconciliation",objective_id="UNVERIFIED",objective_ref="UNVERIFIED",approved_question="UNVERIFIED",synthetic_data=False)
        self.assertEqual(g.check_task(t),[])
        r=result(t);r.update(agent_id="RD",objective_id="UNVERIFIED",synthetic_data=False)
        self.assertEqual(g.check_result(t,r),[])
        r["method_decisions"]=[{"decision_id":"unexpected decision"}]
        self.assertTrue(g.check_result(t,r))
    def test_unverified_scope_outside_bootstrap(self):
        t=task();t["objective_ref"]="UNVERIFIED"
        self.assertTrue(g.check_task(t))
    def test_teachback_is_required(self):
        t=task();t["requires_human_acceptance"]=True
        r=result(t);r["human_acceptance"]={"record_ref":"synthetic example","approver":"mock investigator","scope":"synthetic","date":"2026-12-29"}
        self.assertTrue(any("human_comprehension" in x for x in g.check_result(t,r)))
    def test_case_variants_unverified_block(self):
        t=task();t["objective_ref"]=" unverified "
        self.assertTrue(g.check_task(t))
    def test_frozen_question_and_version(self):
        t=task();r=result(t);r["approved_question"]="different question"
        self.assertTrue(g.check_result(t,r))
        r=result(t);r["objective_ref"]="different version"
        self.assertTrue(g.check_result(t,r))
        r=result(t);t["description"]="revised task"
        self.assertTrue(g.check_result(t,r))
    def test_pre_execution_comprehension(self):
        t=task();t.update(mode="approved_real_analysis",synthetic_data=False,requires_human_acceptance=True,
          approval_reference={"record_ref":"synthetic test approval","approver":"mock individual","scope":"test only","date":"2026-12-29"})
        self.assertTrue(any("pre_execution_comprehension" in x for x in g.check_task(t)))
    def test_review_identity_must_differ(self):
        t=task();r=result(t);r["independent_review"]["identity"]=t["owner"]
        self.assertTrue(g.check_result(t,r))
    def test_synthetic_label_required(self):
        t=task();t["synthetic_data"]=False
        self.assertTrue(g.check_task(t))
if __name__=="__main__":
    unittest.main()
