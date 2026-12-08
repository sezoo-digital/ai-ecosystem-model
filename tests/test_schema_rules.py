"""The hand-coded validator rule sets must match the conditional rules in the LinkML schema."""
import sys
import unittest
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import common


class SchemaRuleSyncTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(common.SCHEMA_FILE, encoding="utf-8") as f:
            cls.schema = yaml.safe_load(f)
        cls.all_relations = set(cls.schema["enums"]["RelationKindEnum"]["permissible_values"])

    def listed(self, cls_name, description_prefix, slot):
        for rule in self.schema["classes"][cls_name]["rules"]:
            if rule["description"].startswith(description_prefix):
                return set(rule["preconditions"]["slot_conditions"][slot]["equals_string_in"])
        self.fail(f"no {cls_name} rule starting {description_prefix!r}")

    def test_no_evolution_kinds(self):
        self.assertEqual(set(common.NO_EVOLUTION_KINDS),
                         self.listed("Node", "evolution_stage is for", "kind"))

    def test_no_market_relations(self):
        self.assertEqual(set(common.NO_MARKET_RELATIONS),
                         self.listed("Edge", "Market-structure fields", "relation_kind"))

    def test_normative_status_required_and_absent(self):
        self.assertEqual(set(common.NEEDS_NORMATIVE_RELATIONS),
                         self.listed("Edge", "normative_status is required", "relation_kind"))
        self.assertEqual(self.all_relations - set(common.NEEDS_NORMATIVE_RELATIONS),
                         self.listed("Edge", "normative_status is absent", "relation_kind"))

    def test_operational_evidence_kinds(self):
        self.assertEqual(self.all_relations - set(common.OPEV_KINDS),
                         self.listed("Edge", "operational_evidence applies only", "relation_kind"))

    def test_protocol_plane_only_on_protocol_calls(self):
        self.assertEqual(self.all_relations - {"protocol_call"},
                         self.listed("Edge", "protocol_plane must be absent", "relation_kind"))