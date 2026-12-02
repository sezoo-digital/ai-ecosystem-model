"""Consistency checks between schema enums and scripts/common.py mappings."""
import sys
import unittest
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import common


class CommonConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(common.SCHEMA_FILE, "r", encoding="utf-8") as f:
            cls.schema = yaml.safe_load(f)

    def test_relation_domains_matches_schema_enum(self):
        enum_vals = set(self.schema["enums"]["RelationKindEnum"]["permissible_values"].keys())
        self.assertEqual(enum_vals, set(common.RELATION_DOMAINS.keys()))
        for rkind, doms in common.RELATION_DOMAINS.items():
            self.assertTrue(doms, f"Expected non-empty domains for {rkind}")

    def test_edge_styles_covers_all_relation_kinds(self):
        enum_vals = set(self.schema["enums"]["RelationKindEnum"]["permissible_values"].keys())
        self.assertEqual(enum_vals, set(common.EDGE_STYLES.keys()))

    def test_node_shapes_covers_all_node_kinds(self):
        enum_vals = set(self.schema["enums"]["NodeKindEnum"]["permissible_values"].keys())
        self.assertEqual(enum_vals, set(common.NODE_SHAPES.keys()))

    def test_opev_kinds_are_valid_relation_kinds(self):
        enum_vals = set(self.schema["enums"]["RelationKindEnum"]["permissible_values"].keys())
        self.assertTrue(common.OPEV_KINDS.issubset(enum_vals))


if __name__ == "__main__":
    unittest.main()
