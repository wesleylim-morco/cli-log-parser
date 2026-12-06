import unittest

from log_parser import parse_line, passes_filters


class TestParseLine(unittest.TestCase):
    def test_normal_line(self):
        result = parse_line("2026-09-21 17:55:54 ERROR    Failed to connect to database")
        self.assertEqual(result, ("2026-09-21 17:55:54", "ERROR", "Failed to connect to database"))

    def test_single_space_after_level(self):
        # CRITICAL is 8 letters long, so it only has one space after it
        result = parse_line("2026-09-21 18:05:01 CRITICAL Out of memory")
        self.assertEqual(result, ("2026-09-21 18:05:01", "CRITICAL", "Out of memory"))

    def test_newline_is_removed(self):
        result = parse_line("2026-09-21 17:59:10 INFO     User 212 logged in\n")
        self.assertEqual(result[2], "User 212 logged in")

    def test_garbage_line_returns_none(self):
        self.assertIsNone(parse_line("this is garbage"))

    def test_blank_line_returns_none(self):
        self.assertIsNone(parse_line(""))

    def test_line_without_message_returns_none(self):
        self.assertIsNone(parse_line("2026-09-21 17:55:54 ERROR"))


class TestPassesFilters(unittest.TestCase):
    def test_no_filters_shows_everything(self):
        self.assertTrue(passes_filters("INFO", "User 212 logged in"))

    def test_matching_level_passes(self):
        self.assertTrue(passes_filters("ERROR", "File not found", level_filter="ERROR"))

    def test_different_level_is_skipped(self):
        self.assertFalse(passes_filters("INFO", "File not found", level_filter="ERROR"))

    def test_search_ignores_capitals(self):
        self.assertTrue(passes_filters("CRITICAL", "Database connection pool exhausted", search="database"))

    def test_search_not_found_is_skipped(self):
        self.assertFalse(passes_filters("ERROR", "File not found", search="database"))

    def test_both_filters_must_pass(self):
        # Right level, but the message doesn't contain the search word
        self.assertFalse(passes_filters("ERROR", "Timeout while fetching 46", level_filter="ERROR", search="database"))


if __name__ == "__main__":
    unittest.main()