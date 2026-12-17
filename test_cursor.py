import unittest
from check_cursor import check, build_client_configs


class CursorTest(unittest.TestCase):
    def test_config(self):
        config = build_client_configs()["cursor"]["config"]
        config["mcpServers"]["another"] = {}
        self.assertIsNone(check(config))
        entry = config["mcpServers"]["unlimitgen"]
        entry["headers"]["Authorization"] = "Bearer sensitive"
        self.assertTrue(check(config))
        self.assertNotIn("sensitive", check(config))
        entry["url"] = "https://example.org/mcp"
        self.assertIn("endpoint", check(config))

    def test_malformed(self):
        for config in (None, [], {}, {"mcpServers": []}):
            self.assertTrue(check(config))
