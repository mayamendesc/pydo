import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import app


class TestApp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "pydo.json"
        patcher = mock.patch.object(app, "DB", self.db)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_add(self):
        n = app.add("buy milk")
        self.assertEqual(n, 1)
        items = json.loads(self.db.read_text())
        self.assertEqual(items[0]["task"], "buy milk")

    def test_complete(self):
        app.add("buy milk")
        app.complete(0)
        items = json.loads(self.db.read_text())
        self.assertTrue(items[0]["done"])


if __name__ == "__main__":
    unittest.main()
