import unittest

from scripts.controller_progress import is_meaningful_path, remote_matches


class ControllerProgressTests(unittest.TestCase):
    def test_hypothesis_and_search_log_are_meaningful(self):
        self.assertTrue(is_meaningful_path("research/HYPOTHESES.md"))
        self.assertTrue(is_meaningful_path("research/SEARCH_LOG.md"))

    def test_new_research_notes_are_meaningful(self):
        self.assertTrue(is_meaningful_path("research/NEW_SOURCE_NOTES.md"))

    def test_research_prompt_changes_are_meaningful(self):
        self.assertTrue(is_meaningful_path("LITERATURE_CRYPTO_HYPOTHESIS_RESEARCH_PROMPT.txt"))

    def test_task_cycle_and_handoff_bookkeeping_are_not_meaningful(self):
        self.assertFalse(is_meaningful_path("research/TASK_CYCLE_4663.md"))
        self.assertFalse(is_meaningful_path("research/HANDOFF.md"))

    def test_backups_and_non_research_files_are_not_meaningful(self):
        self.assertFalse(is_meaningful_path("research/HANDOFF.md.bak.123"))
        self.assertFalse(is_meaningful_path("research_state/workflow_run_diagnostics.jsonl"))
        self.assertFalse(is_meaningful_path(".github/workflows/main.yml"))
        self.assertFalse(is_meaningful_path("README.md"))

    def test_remote_sha_must_match_before_progress_is_credited(self):
        self.assertTrue(remote_matches("abc", "abc"))
        self.assertFalse(remote_matches("abc", "def"))
        self.assertTrue(remote_matches("abc", None))


if __name__ == "__main__":
    unittest.main()
