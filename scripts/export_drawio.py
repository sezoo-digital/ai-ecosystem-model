#!/usr/bin/env python3
"""
Draw.io Multi-Page XML Exporter for AI Ecosystem Model (v3.1).
Outputs: static/exports/ai_ecosystem.drawio
"""

import sys
import yaml
import html
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from common import (
    MODEL_FILE,
    PROJECT_ROOT,
    RELATION_DOMAINS,
    configure_utf8_stdio,
    get_domain_colors,
    get_edge_style as get_common_edge_style,
    get_node_shape,
)

configure_utf8_stdio()


def get_drawio_style(kind, domains):
    fill, stroke = get_domain_colors(domains)
    base_shape = get_node_shape(kind, "drawio")
    return f"{base_shape}fillColor={fill};strokeColor={stroke};strokeWidth=2;fontColor=#0F172A;"


def get_edge_style(relation_kind):
    st = get_common_edge_style(relation_kind)
    width = int(st["width"]) if float(st["width"]).is_integer() else st["width"]
    dashed = "dashed=1;" if st["dashed"] else ""
    return f"edgeStyle=orthogonalEdgeStyle;rounded=1;strokeColor={st['color']};strokeWidth={width};{dashed}html=1;"

def render_diagram_page(page_id, page_name, clusters, nodes, edges):
    xml = [
        f'  <diagram id="{page_id}" name="{html.escape(page_name, quote=True)}">',
        '    <mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169">',
        '      <root>',
        '        <mxCell id="0"/>',
        '        <mxCell id="1" parent="0"/>'
    ]

    nodes_by_cluster = {}
    for n in nodes.values():
        cid = n.get("cluster", "cluster_default")
        nodes_by_cluster.setdefault(cid, []).append(n)

    cluster_map = {c["id"]: c.get("label", c["id"]) for c in clusters}

    cluster_x = 40
    for cid, cnodes in nodes_by_cluster.items():
        clabel = html.escape(cluster_map.get(cid, cid), quote=True)
        container_width = 280
        container_height = 80 + (len(cnodes) * 115)

        container_style = "swimlane;startSize=30;rounded=1;arcSize=8;fillColor=#F8FAFC;strokeColor=#CBD5E1;strokeWidth=1.5;fontStyle=1;fontSize=12;fontColor=#334155;"
        xml.append(f'        <mxCell id="{page_id}_{cid}" value="{clabel}" style="{container_style}" vertex="1" parent="1">')
        xml.append(f'          <mxGeometry x="{cluster_x}" y="40" width="{container_width}" height="{container_height}" as="geometry"/>')
        xml.append('        </mxCell>')

        node_y = 50
        for n in cnodes:
            raw_label = f"<b>{n['label']}</b>"
            if n.get("sublabel"):
                raw_label += f"<br/><small>{n['sublabel']}</small>"

            lbl_escaped = html.escape(raw_label, quote=True)
            kind = n.get("kind", "organisation")
            domains_list = n.get("domains", [])
            style = get_drawio_style(kind, domains_list)

            attrs = {
                "kind": kind,
                "domains": ", ".join(domains_list),
                "cluster": cid,
                "jurisdictions": ", ".join(n.get("jurisdictions", ["global"])),
                "eu_ai_act_roles": ", ".join(n.get("eu_ai_act_roles", [])),
                "nist_functions": ", ".join(n.get("nist_functions", [])),
                "evolution_stage": n.get("evolution_stage") or "",
                "cardinality_min": str(n.get("cardinality_log10_min", "")),
                "cardinality_max": str(n.get("cardinality_log10_max", "")),
                "cardinality_unit": str(n.get("cardinality_unit", "")),
            }
            for k, v in n.get("properties", {}).items():
                attrs[k] = str(v)

            attrs_str = " ".join([f'{html.escape(k, quote=True)}="{html.escape(str(v), quote=True)}"' for k, v in attrs.items()])

            xml.append(f'        <object id="{n["id"]}" label="{lbl_escaped}" {attrs_str}>')
            xml.append(f'          <mxCell style="{style}" vertex="1" parent="{page_id}_{cid}">')
            xml.append(f'            <mxGeometry x="30" y="{node_y}" width="220" height="75" as="geometry"/>')
            xml.append('          </mxCell>')
            xml.append('        </object>')
            node_y += 110

        cluster_x += 320

    for e in edges:
        elbl = html.escape(e.get("label", ""), quote=True)
        rkind = e.get("relation_kind", "data_flow")
        style = get_edge_style(rkind)
        eid = html.escape(e.get("id", f"{page_id}_{e['from']}_{e['to']}"), quote=True)
        asym = html.escape(str(e.get("power_asymmetry", "")), quote=True)
        scost = html.escape(str(e.get("switching_cost", "")), quote=True)
        polarity = html.escape(str(e.get("polarity", "neutral")), quote=True)
        plane = html.escape(str(e.get("protocol_plane", "NONE")), quote=True)
        opev = html.escape(str(e.get("operational_evidence", "")), quote=True)

        edge_attrs = f'power_asymmetry="{asym}" switching_cost="{scost}" polarity="{polarity}" protocol_plane="{plane}" relation_kind="{html.escape(rkind, quote=True)}" operational_evidence="{opev}"'

        xml.append(f'        <mxCell id="{eid}" value="{elbl}" style="{style}" edge="1" source="{e["from"]}" target="{e["to"]}" parent="1" {edge_attrs}>')
        xml.append('          <mxGeometry relative="1" as="geometry"/>')
        xml.append('        </mxCell>')

    xml.append('      </root>')
    xml.append('    </mxGraphModel>')
    xml.append('  </diagram>')
    return "\n".join(xml)

def main():
    model_file = PROJECT_ROOT / "model" / "ai_ecosystem.yaml"
    if not model_file.exists():
        sys.exit(f"[ERROR] Model file not found at: {model_file}")

    with open(model_file, "r", encoding="utf-8") as f:
        model = yaml.safe_load(f)

    export_path = PROJECT_ROOT / "static" / "exports"
    export_path.mkdir(parents=True, exist_ok=True)
    target_file = export_path / "ai_ecosystem.drawio"

    clusters = model.get("clusters", [])
    xml = ['<mxfile host="app.diagrams.net">']

    # Page 1: Master Model
    all_nodes = {n["id"]: n for n in model["nodes"]}
    xml.append(render_diagram_page("master_view", "1. Master Model (All Elements)", clusters, all_nodes, model["edges"]))

    # Pages 2-4: Dedicated Domain Projections (using derived relation_kind domains)
    domain_views = [
        ("view_economic",   "2. Economic & Capital Flows",        "economic"),
        ("view_governance", "3. Governance & Regulatory Lens",    "governance"),
        ("view_technical",  "4. Technical & Protocol Architecture","technical"),
    ]

    for vid, vtitle, dom in domain_views:
        f_nodes = {n["id"]: n for n in model["nodes"] if dom in n.get("domains", [])}
        f_edges = [
            e for e in model["edges"]
            if dom in RELATION_DOMAINS.get(e.get("relation_kind", ""), [])
            and e["from"] in f_nodes and e["to"] in f_nodes
        ]
        xml.append(render_diagram_page(vid, vtitle, clusters, f_nodes, f_edges))

    xml.append('</mxfile>')
    target_file.write_text("\n".join(xml), encoding="utf-8")
    print(f"[OK] Draw.io multi-page export created: {target_file.name}")

if __name__ == "__main__":
    main()
