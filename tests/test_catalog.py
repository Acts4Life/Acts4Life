import json
from pathlib import Path
import unittest

class CatalogTests(unittest.TestCase):
    def test_template_inputs(self):
        data = json.loads(Path("template.example.json").read_text())
        self.assertTrue({"company_name", "brand", "services", "schedules", "ai_provider"} <= data.keys())
    def test_catalog(self):
        text = Path("README.md").read_text()
        self.assertIn("| Project | Access |", text)
        self.assertNotIn("192.168.", text)
