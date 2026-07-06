import unittest
import subprocess
import sys
import json
import tempfile
from pathlib import Path

class TestLoopWizard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cli_path = Path(__file__).resolve().parent.parent / "loop_wizard.py"
        if not cls.cli_path.exists():
            raise FileNotFoundError(f"loop_wizard.py not found at {cls.cli_path}")

    def _write_answers_json(self, answers_dict, temp_dir):
        answers_path = Path(temp_dir) / "answers.json"
        with open(answers_path, "w") as f:
            json.dump(answers_dict, f, indent=2)
        return answers_path

    def _run_cli(self, args, input_data=None):
        cmd = [sys.executable, str(self.cli_path)] + args
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            input=input_data,
            check=False
        )
        return result

    def setUp(self):
        self.valid_answers = {
            "goal": "Generate guard-railed agent loops from an 8-question interview",
            "done_check": "tests pass and all 4 dialects render with no leftover placeholders",
            "cadence": "daily",
            "budget_max_iters": "20",
            "budget_max_tokens": "100000",
            "budget_max_wall": "2h",
            "budget_on_exhaust": "park and report",
            "may_touch": ["."],
            "read_only": [],
            "forbidden": ["publishing without owner approval"],
            "human_gates": "public release",
            "delegation_model": "hierarchical",
            "delegation_subdelegate": "yes",
            "memory_path": "./memory"
        }

    def test_refuses_empty_done_check(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            answers = self.valid_answers.copy()
            answers["done_check"] = ""
            answers_path = self._write_answers_json(answers, tmpdir)

            result = self._run_cli(["--from", str(answers_path), "--out", tmpdir, "--dialect", "claude-goal"])
            self.assertEqual(result.returncode, 2)
            self.assertIn("Refusing to emit", result.stderr)

    def test_valid_emits_objectives(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            answers_path = self._write_answers_json(self.valid_answers, tmpdir)
            output_dir = Path(tmpdir) / "output"
            output_dir.mkdir()

            result = self._run_cli(["--from", str(answers_path), "--out", str(output_dir), "--dialect", "claude-goal"])
            self.assertEqual(result.returncode, 0, f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}")

            objectives_path = output_dir / "objectives.json"
            self.assertTrue(objectives_path.exists())

            with open(objectives_path, "r") as f:
                objectives_data = json.load(f)

            self.assertIn("goal", objectives_data)
            self.assertIn("done_check", objectives_data)
            self.assertIn("constraints", objectives_data)
            self.assertIn("budgets", objectives_data)
            self.assertIn("human_gates", objectives_data)

            self.assertEqual(objectives_data["budgets"]["max_iters"], 20)
            self.assertIsInstance(objectives_data["budgets"]["max_iters"], int)
            self.assertEqual(objectives_data["budgets"]["max_wall"], "2h")

    def test_all_dialects_render_clean(self):
        dialects = ["claude-goal", "claude-loop", "hermes-cron", "loop-spec"]
        for dialect in dialects:
            with self.subTest(dialect=dialect):
                with tempfile.TemporaryDirectory() as tmpdir:
                    answers_path = self._write_answers_json(self.valid_answers, tmpdir)
                    output_dir = Path(tmpdir) / "output"
                    output_dir.mkdir()

                    result = self._run_cli(["--from", str(answers_path), "--out", str(output_dir), "--dialect", dialect])
                    self.assertEqual(result.returncode, 0, f"Dialect: {dialect}\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}")

                    matches = list(output_dir.glob(f"loop.{dialect}.*"))
                    self.assertTrue(matches, f"No loop file emitted for dialect {dialect}")
                    loop_file_path = matches[0]
                    loop_file_name = loop_file_path.name

                    with open(loop_file_path, "r") as f:
                        content = f.read()
                        self.assertNotIn("{{", content, f"Placeholder '{{' found in {loop_file_name} for dialect {dialect}")
                        self.assertNotIn("}}", content, f"Placeholder '}}' found in {loop_file_name} for dialect {dialect}")

    def test_agent_lists_questions(self):
        result = self._run_cli(["--agent"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("done_check", result.stdout) # Check for raw string first
        try:
            questions = json.loads(result.stdout)
            self.assertIsInstance(questions, list)
            self.assertIn("done_check", questions)
            self.assertIn("goal", questions)
            self.assertIn("budget_max_iters", questions)
        except json.JSONDecodeError:
            self.fail(f"Agent output is not valid JSON: {result.stdout}")

if __name__ == "__main__":
    unittest.main()
