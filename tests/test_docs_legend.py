"""The generated legend must list exactly the schema's enum values for market properties."""
import re
import sys
import unittest
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import common
import generate_docs


def load_schema():
    with open(common.SCHEMA_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)


class LegendTests(unittest.TestCase):
    def test_market_dynamics_rows_match_schema(self):
        schema = load_schema()
        expected = set()
        for enum in ("EvolutionStageEnum", "PowerAsymmetryEnum", "SwitchingCostEnum"):
            expected |= set(schema["enums"][enum]["permissible_values"])
        # Rows whose first cell is empty or a bold property name: "| **`x`** | `value` |", "| | `value` |"
        row = re.compile(r"^\|\s*(?:\*\*`\w+`\*\*)?\s*\|\s*`(\w+)`\s*\|", re.M)
        self.assertEqual(expected, set(row.findall(generate_docs.build_notation_table())))

    def test_every_kind_and_relation_is_in_the_legend(self):
        schema = load_schema()
        text = generate_docs.build_notation_table()
        for enum in ("NodeKindEnum", "RelationKindEnum"):
            for value in schema["enums"][enum]["permissible_values"]:
                self.assertIn(f"`{value}`", text, f"{value} missing from legend")