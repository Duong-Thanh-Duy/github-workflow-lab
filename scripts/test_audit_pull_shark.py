import json
import subprocess
import unittest
from unittest.mock import patch

from audit_pull_shark import audit, summarize, validate_login


class AuditTests(unittest.TestCase):
    def test_tier_boundaries(self):
        for count, target, remaining in [(0, 2, 2), (2, 16, 14), (16, 128, 112),
                                         (22, 128, 106), (128, 1024, 896), (1024, None, None)]:
            with self.subTest(count=count):
                summary = summarize("thanhduykx", count)
                self.assertEqual((summary["next_pull_shark_target"], summary["remaining"]),
                                 (target, remaining))

    def test_reject_invalid_counts(self):
        for count in [-1, True, "22", None]:
            with self.assertRaises(ValueError):
                summarize("duy", count)

    def test_reject_invalid_usernames(self):
        for login in ["", "-duy", "duy-", "duy is:open", "a" * 40]:
            with self.assertRaises(ValueError):
                validate_login(login)

    @patch("audit_pull_shark.subprocess.run")
    def test_query_count_is_not_limited_to_one_page(self, run):
        run.return_value = subprocess.CompletedProcess([], 0, json.dumps({"data": {"search": {"issueCount": 1234}}}))
        self.assertEqual(audit("duy")["merged_prs_visible_to_current_login"], 1234)
        self.assertEqual(run.call_args.kwargs["timeout"], 30)

    @patch("audit_pull_shark.subprocess.run")
    def test_external_errors_do_not_produce_a_count(self, run):
        for response in [subprocess.CompletedProcess([], 1, ""),
                         subprocess.CompletedProcess([], 0, '{"errors":[{"message":"denied"}]}')]:
            run.return_value = response
            with self.assertRaises(RuntimeError):
                audit("duy")


if __name__ == "__main__":
    unittest.main()
