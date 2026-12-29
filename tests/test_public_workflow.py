import importlib.util
from pathlib import Path
import tempfile
import unittest
import governance

ROOT = Path(__file__).resolve().parents[1]

class TestPublicWorkflow(unittest.TestCase):
    def test_private_context_prompt(self):
        task=governance.load(ROOT/"examples/bootstrap_task.json")
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"context.local.md"
            path.write_text("Authorized synthetic context fixture",encoding="utf-8")
            prompt=governance.prompt(task,path)
            self.assertIn("Authorized synthetic context fixture",prompt)
            self.assertIn("not independent proof of authorization",prompt)
    def test_synthetic_demo_runs(self):
        spec=importlib.util.spec_from_file_location("demo",ROOT/"examples/run_demo.py")
        demo=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(demo)
        with tempfile.TemporaryDirectory() as d:
            task,result=demo.run(d)
            self.assertEqual(governance.check_result(task,result),[])
            self.assertTrue(result["synthetic_data"])
            self.assertEqual(result["status"],"ready_for_review")
            self.assertIsNone(result["independent_review"])
            self.assertEqual(governance.load(Path(d)/"synthetic_summary.json")["difference_B_minus_A"],3)
    def test_scope_prompt_frozen_record(self):
        t=governance.load(ROOT/"examples/bootstrap_task.json")
        prompt=governance.prompt(t)
        self.assertIn(governance.fingerprint(t),prompt)
        self.assertIn("Result field guide",prompt)
    def test_public_baseline_is_placeholder(self):
        self.assertIn("public placeholder",(ROOT/"PROJECT_BASELINE.md").read_text())
        self.assertFalse((ROOT/"project_context.local.md").exists())
