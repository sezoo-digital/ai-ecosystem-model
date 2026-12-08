#!/usr/bin/env python3
"""
Shared constants, schema-derived mappings, and helpers for AI Ecosystem Model scripts.

Single source of truth for:
- Project paths (PROJECT_ROOT, MODEL_FILE, SCHEMA_FILE)
- Schema-derived RELATION_DOMAINS (read from RelationKindEnum.permissible_values annotations)
- Channel relation kinds eligible for operational_evidence (OPEV_KINDS)
- Visual palettes, node shapes, and edge styles shared across docs and diagram exporters
- Formatting and VSM frame-role helpers
"""

import sys
from pathlib import Path
import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
MODEL_FILE = PROJECT_ROOT / "model" / "ai_ecosystem.yaml"
SCHEMA_FILE = PROJECT_ROOT / "schema" / "ai_ecosystem_schema.yaml"

# Domain visual precedence & shared hex palette (fill, border/stroke)
DOMAIN_PRECEDENCE = ("governance", "economic", "technical")

DOMAIN_COLORS = {
    "governance": ("#FFF1F0", "#F5222D"),
    "economic":   ("#F6FFED", "#52C41A"),
    "technical":  ("#E6F7FF", "#1890FF"),
    "default":    ("#F8FAFC", "#64748B"),
}

DOMAIN_MERMAID_CLASS = {
    "governance": "gov",
    "economic":   "econ",
    "technical":  "tech",
    "default":    "default",
}

# Mirrored from the Node/Edge `rules` in the LinkML schema; tests/test_schema_rules.py keeps them in sync.
NO_EVOLUTION_KINDS = frozenset({
    "public_authority", "statutory_authority", "private_oversight_body", "person", "threat_actor"})
NO_MARKET_RELATIONS = frozenset({
    "statutory_mandate", "governance_control", "liability_exposure", "physical_constraint",
    "adversarial_attack", "impact", "data_flow", "algedonic_signal"})
NEEDS_NORMATIVE_RELATIONS = frozenset({"statutory_mandate", "governance_control", "contractual_term"})


# Channel-type relations for which operational_evidence is meaningful (mirrors schema rules)
OPEV_KINDS = {
    "statutory_mandate",
    "governance_control",
    "protocol_call",
    "algedonic_signal",
    "data_flow",
}

# Node shapes keyed by NodeKindEnum across all visual renderers
NODE_SHAPES = {
    "statutory_authority": {
        "mermaid": "hexagon",
        "yed": "hexagon",
        "drawio": "shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;",
    },
    "public_authority": {
        "mermaid": "hexagon",
        "yed": "hexagon",
        "drawio": "shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;",
    },
    "private_oversight_body": {
        "mermaid": "stadium",
        "yed": "roundrectangle",
        "drawio": "rounded=1;whiteSpace=wrap;html=1;arcSize=50;",
    },
    "organisation": {
        "mermaid": "rect",
        "yed": "rectangle",
        "drawio": "rounded=0;whiteSpace=wrap;html=1;",
    },
    "person": {
        "mermaid": "circle",
        "yed": "ellipse",
        "drawio": "ellipse;whiteSpace=wrap;html=1;",
    },
    "threat_actor": {
        "mermaid": "hexagon",
        "yed": "hexagon",
        "drawio": "shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;",
    },
    "software_service": {
        "mermaid": "rounded",
        "yed": "roundrectangle",
        "drawio": "rounded=1;whiteSpace=wrap;html=1;arcSize=15;",
    },
    "control_component": {
        "mermaid": "subproc",
        "yed": "roundrectangle",
        "drawio": "shape=process;whiteSpace=wrap;html=1;backgroundOutline=1;",
    },
    "data_store": {
        "mermaid": "cylinder",
        "yed": "roundrectangle",
        "drawio": "shape=cylinder;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;",
    },
    "commons": {
        "mermaid": "stadium",
        "yed": "roundrectangle",
        "drawio": "rounded=1;whiteSpace=wrap;html=1;arcSize=50;",
    },
}

DEFAULT_NODE_SHAPE = NODE_SHAPES["organisation"]

# Edge visual styles keyed by RelationKindEnum across Mermaid, Draw.io, and yEd
EDGE_STYLES = {
    "algedonic_signal": {
        "color": "#B91C1C",
        "dashed": False,
        "width": 4.0,
        "mermaid_style": "thick",
        "prefix": "🚨 ",
    },
    "commercial_flow": {
        "color": "#16A34A",
        "dashed": False,
        "width": 3.0,
        "mermaid_style": "thick",
        "prefix": "",
    },
    "resource_supply": {
        "color": "#16A34A",
        "dashed": False,
        "width": 3.0,
        "mermaid_style": "thick",
        "prefix": "",
    },
    "statutory_mandate": {
        "color": "#722ED1",
        "dashed": False,
        "width": 3.0,
        "mermaid_style": "thick",
        "prefix": "",
    },
    "liability_exposure": {
        "color": "#DC2626",
        "dashed": True,
        "width": 2.0,
        "mermaid_style": "dashed",
        "prefix": "",
    },
    "contractual_term": {
        "color": "#DC2626",
        "dashed": True,
        "width": 2.0,
        "mermaid_style": "dashed",
        "prefix": "",
    },
    "impact": {
        "color": "#DC2626",
        "dashed": False,
        "width": 2.5,
        "mermaid_style": "solid",
        "prefix": "",
    },
    "governance_control": {
        "color": "#E11D48",
        "dashed": True,
        "width": 2.0,
        "mermaid_style": "dashed",
        "prefix": "",
    },
    "competitive_pressure": {
        "color": "#D97706",
        "dashed": True,
        "width": 2.0,
        "mermaid_style": "dashed",
        "prefix": "",
    },
    "physical_constraint": {
        "color": "#7C3AED",
        "dashed": False,
        "width": 2.5,
        "mermaid_style": "dashed",
        "prefix": "",
    },
    "adversarial_attack": {
        "color": "#B91C1C",
        "dashed": True,
        "width": 2.0,
        "mermaid_style": "dashed",
        "prefix": "⚡ ",
    },
    "protocol_call": {
        "color": "#2563EB",
        "dashed": False,
        "width": 2.0,
        "mermaid_style": "solid",
        "prefix": "",
    },
    "data_flow": {
        "color": "#64748B",
        "dashed": False,
        "width": 1.5,
        "mermaid_style": "solid",
        "prefix": "",
    },
}

DEFAULT_EDGE_STYLE = {
    "color": "#64748B",
    "dashed": False,
    "width": 1.5,
    "mermaid_style": "solid",
    "prefix": "",
}


def configure_utf8_stdio():
    """Force UTF-8 console output on Windows."""
    if sys.platform == "win32":
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_relation_domains(schema_path=SCHEMA_FILE):
    """Derive relation_kind -> [domains] from RelationKindEnum annotations in the LinkML schema."""
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = yaml.safe_load(f)
    permissible = schema["enums"]["RelationKindEnum"]["permissible_values"]
    result = {}
    for rkind, spec in permissible.items():
        ann = (spec or {}).get("annotations", {})
        raw = ann.get("domains", "")
        if isinstance(raw, str):
            result[rkind] = [d.strip() for d in raw.split(",") if d.strip()]
        elif isinstance(raw, list):
            result[rkind] = list(raw)
        else:
            result[rkind] = []
    return result


RELATION_DOMAINS = load_relation_domains() if SCHEMA_FILE.exists() else {}


def get_primary_domain(domains):
    """Return the highest-precedence domain key for visual styling."""
    for dom in DOMAIN_PRECEDENCE:
        if dom in (domains or ()):
            return dom
    return "default"


def get_domain_colors(domains):
    """Return (fill_hex, stroke_hex) for a node's domains list."""
    return DOMAIN_COLORS[get_primary_domain(domains)]


def get_mermaid_node_class(node):
    """Return the Mermaid classDef name ('gov', 'econ', 'tech', 'default') for a node."""
    if node.get("kind") == "threat_actor":
        return "gov"
    return DOMAIN_MERMAID_CLASS[get_primary_domain(node.get("domains", []))]


def get_node_shape(kind, renderer):
    """Return the shape token for a NodeKindEnum value and target renderer ('mermaid', 'yed', 'drawio')."""
    return NODE_SHAPES.get(kind, DEFAULT_NODE_SHAPE)[renderer]


def get_edge_style(relation_kind):
    """Return the unified edge style dict for a RelationKindEnum value."""
    return EDGE_STYLES.get(relation_kind, DEFAULT_EDGE_STYLE)


def format_cardinality(node):
    """Format a node's log10 cardinality range for display."""
    c_min = node.get("cardinality_log10_min")
    c_max = node.get("cardinality_log10_max")
    unit = node.get("cardinality_unit", "")
    if c_min is not None and c_max is not None:
        if c_min == c_max:
            return f"10^{c_min:g} {unit}"
        return f"10^{c_min:g}–10^{c_max:g} {unit}"
    return "—"


def build_vsm_role_map(model):
    """Build a lookup mapping (frame_id, node_id) -> vsm_role."""
    role_map = {}
    for frame in model.get("frames", []):
        fid = frame.get("id")
        for role in frame.get("roles", []):
            role_map[(fid, role.get("node"))] = role.get("role")
    return role_map
