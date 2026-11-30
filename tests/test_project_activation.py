import unittest

from scripts.project_activation import is_research_active


class ProjectActivationTests(unittest.TestCase):
    def test_explicit_active_marker_enables_worker(self):
        self.assertTrue(is_research_active("Project status: ACTIVE\n"))

    def test_explicit_closed_marker_disables_worker(self):
        self.assertFalse(is_research_active("Project status: CLOSED / STANDBY\n"))

    def test_current_legacy_closed_handoff_disables_worker(self):
        self.assertFalse(is_research_active("Project remains CLOSED / STANDBY.\n"))

    def test_unmarked_or_ambiguous_handoff_fails_closed(self):
        self.assertFalse(is_research_active("Project is in a research state.\n"))

    def test_closed_state_wins_if_both_markers_are_present(self):
        text = "Project status: ACTIVE\nProject status: CLOSED / STANDBY\n"
        self.assertFalse(is_research_active(text))


if __name__ == "__main__":
    unittest.main()
