"""The PR gate file (.github/kritva-gate.json) names the exact check names the main ruleset requires.

The file is the kritva-program manifest export for this repository (pr_gate.py export, kritva-program D-237). These tests
check what can be checked here: the list equals the ruleset's names, every name is a check that a job in .github/workflows
produces, and the remote gate waits for progress-check. Standard library only.
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "pipeline"))
import pr_gate as G  # noqa: E402

GATE = json.loads((ROOT / ".github" / "kritva-gate.json").read_text(encoding="utf-8"))


def job_check_names():
    """Check names that jobs in .github/workflows produce: a job's name, or its id when it has no name and no matrix."""
    names = set()
    for wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        lines = wf.read_text(encoding="utf-8").splitlines()
        try:
            start = lines.index("jobs:")
        except ValueError:
            continue
        job, name, matrix = None, None, False
        for line in lines[start + 1:] + ["  __end__:"]:
            m = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", line)
            if m:
                if job:
                    if name:
                        names.add(name)
                    elif not matrix:
                        names.add(job)
                job, name, matrix = m.group(1), None, False
                continue
            n = re.match(r"^    name:\s*(.+?)\s*$", line)
            if n:
                name = n.group(1).strip("'\"")
            if re.match(r"^      matrix:", line):
                matrix = True
    return names


class GateFile(unittest.TestCase):
    def test_required_checks_are_the_ruleset_names(self):
        self.assertEqual(GATE["required_github_checks"],
                         ["secret-scan", "commit-message-check", "pr-acceptance-gate", "unit-tests", "readme-check", "progress-check"])

    def test_every_required_check_is_produced_by_a_job_here(self):
        produced = job_check_names()
        self.assertEqual([c for c in GATE["required_github_checks"] if c not in produced], [])

    def test_remote_gate_waits_for_progress_check(self):
        manifest = {"roles": {r: {"holders": []} for r in GATE["required_approvals"]}}
        pr = {"author": "someone", "head_sha": "c" * 40, "reviews": [],
              "checks": [{"workflow": c, "job": c, "state": "SUCCESS"} for c in GATE["required_github_checks"] if c != "progress-check"]}
        r06 = [r for r in G.remote_rules(GATE, manifest, pr) if r["rule"] == "R06"]
        self.assertTrue(any(r["level"] == "FAIL" and "progress-check" in r["message"] for r in r06), r06)
        pr["checks"].append({"workflow": "progress-check", "job": "progress-check", "state": "SUCCESS"})
        r06 = [r for r in G.remote_rules(GATE, manifest, pr) if r["rule"] == "R06"]
        self.assertTrue(r06 and all(r["level"] == "PASS" for r in r06), r06)


if __name__ == "__main__":
    unittest.main()
