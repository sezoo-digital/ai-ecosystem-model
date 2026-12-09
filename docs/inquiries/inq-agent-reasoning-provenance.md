---
id: inq-agent-reasoning-provenance
title: "Can an Enterprise Prove Why an Autonomous Agent Acted?"
sidebar_label: "Reasoning Provenance"
description: "Why delegation trails and action logs alone cannot establish why an agent believed an action was valid when semantic memory lacks dataset, snapshot, and belief-revision lineage."
domains: [technical, governance, economic]
target_audience: [Enterprise Architects, Auditors & Certifiers, Risk & Compliance Officers, Underwriters]
active_nodes:
  - N_ENTERPRISE
  - N_HUMAN_USER
  - N_IDP
  - N_AGENT
  - N_KNOWLEDGE_STORE
  - N_GUARDRAIL
  - N_AUDIT_STORE
  - N_OBSERVE
  - N_TOOL_GATEWAY
  - N_TARGET_SYS
  - N_AFFECTED_PARTY
  - N_AUDITOR
  - N_INSURER
  - N_COURTS
  - N_THREAT_ACTOR
active_edges:
  - from: N_ENTERPRISE
    to: N_IDP
  - from: N_IDP
    to: N_AGENT
  - from: N_IDP
    to: N_TOOL_GATEWAY
  - from: N_HUMAN_USER
    to: N_AGENT
  - from: N_AGENT
    to: N_KNOWLEDGE_STORE
  - from: N_AGENT
    to: N_GUARDRAIL
  - from: N_GUARDRAIL
    to: N_AGENT
  - from: N_GUARDRAIL
    to: N_AUDIT_STORE
  - from: N_AGENT
    to: N_OBSERVE
  - from: N_AGENT
    to: N_TOOL_GATEWAY
  - from: N_TOOL_GATEWAY
    to: N_TARGET_SYS
  - from: N_TARGET_SYS
    to: N_AFFECTED_PARTY
  - from: N_ENTERPRISE
    to: N_AFFECTED_PARTY
  - from: N_AFFECTED_PARTY
    to: N_COURTS
  - from: N_COURTS
    to: N_ENTERPRISE
  - from: N_AUDIT_STORE
    to: N_AUDITOR
  - from: N_OBSERVE
    to: N_AUDITOR
  - from: N_AUDITOR
    to: N_INSURER
  - from: N_INSURER
    to: N_ENTERPRISE
  - from: N_THREAT_ACTOR
    to: N_AGENT
highlight_mode: dim_others
claim_evidence:
  - id: C-PROV-01
    classification: derived
    model_refs: [E_ENT_TO_IDP, E_IDP_TO_AGENT_A2E, E_IDP_TO_GATEWAY, E_GUARDRAIL_TO_AUDIT]
    assumptions:
      - Identity tokens and guardrail logs can establish who held delegated authority and which tool action was permitted, without capturing the retrieved propositions or corpus snapshots that motivated the proposal.
    limitations:
      - Actual log payloads vary by implementation; the graph models node roles and edge semantics rather than individual log schemas.
  - id: C-PROV-02
    classification: represented
    model_refs: [E_AGENT_TO_KNOWLEDGE_RAG, N_KNOWLEDGE_STORE, N_AUDIT_STORE, N_AUDITOR]
    limitations:
      - Absence of a direct edge from N_KNOWLEDGE_STORE to N_AUDIT_STORE or N_AUDITOR reflects current architectural asymmetry in the model, not proof that no enterprise deployment logs retrieval snapshots.
  - id: C-PROV-03
    classification: derived
    model_refs: [E_AUDIT_TO_AUDITOR, E_OBSERVE_TO_AUDITOR, E_AUDITOR_TO_INSURER, E_INSURER_TO_ENT_GATE, E_ENT_LIABILITY_AFFECTED]
    assumptions:
      - When forensic records establish what happened without proving why the agent believed it was valid, audit reliance and underwriting disputes shift liability friction back onto N_ENTERPRISE.
---

# Can an Enterprise Prove Why an Autonomous Agent Acted?

## 1. Executive Summary & Core Thesis

When an autonomous agent harms an affected individual (`E_TARGET_HARM_AFFECTED`), the canonical model places vicarious liability on the deploying enterprise (`E_ENT_LIABILITY_AFFECTED`), while external assurance (`N_AUDITOR`) and algorithmic risk underwriting (`N_INSURER`) depend on forensic records (`E_AUDIT_TO_AUDITOR`) and evaluation telemetry (`E_OBSERVE_TO_AUDITOR`). Today’s enterprise control stack records **delegated authority** (`N_IDP` via `E_IDP_TO_AGENT_A2E` and `E_IDP_TO_GATEWAY`) and **pre-execution action decisions** (`E_GUARDRAIL_TO_AUDIT` into `N_AUDIT_STORE`). However, in the canonical graph `N_KNOWLEDGE_STORE` connects **only** to `N_AGENT` (`E_AGENT_TO_KNOWLEDGE_RAG`) and has no direct audit, observability, or guardrail lineage path to `N_AUDIT_STORE` or `N_AUDITOR`. <!-- claim: C-PROV-02 --> As a result, enterprises can often prove **who authorized** an agent and **what tool call executed**, yet still fail to prove **why the agent believed the action was valid**—leaving a `Type 3` epistemic auditability gap between runtime execution and third-party assurance.

---

## 2. Interactive View (`V_ASSURANCE`)

The **Continuing Assurance** (`V_ASSURANCE`) view below includes both `N_AGENT` and `N_KNOWLEDGE_STORE` alongside identity, guardrail, audit, observability, auditor, and insurer nodes. Notice where `N_KNOWLEDGE_STORE` sits: connected to `N_AGENT`, but isolated from `N_AUDIT_STORE` and `N_AUDITOR`:

<div style={{ position: 'relative', width: '100%', height: '540px', margin: '24px 0' }}>
  <iframe
    src="/viewer/?view=V_ASSURANCE&inquiry=assurance"
    width="100%"
    height="100%"
    style={{ border: '1px solid #282d3c', borderRadius: '8px', backgroundColor: '#14161d' }}
    title="Continuing Assurance and Reasoning Provenance View"
  ></iframe>
</div>

---

## 3. Model Perspective

```mermaid
flowchart TB
    classDef gov fill:#FFF1F0,stroke:#F5222D,stroke-width:2px;
    classDef econ fill:#F6FFED,stroke:#52C41A,stroke-width:2px;
    classDef tech fill:#E6F7FF,stroke:#1890FF,stroke-width:2px;
    classDef tension fill:#FFF1F0,stroke:#F5222D,stroke-dasharray: 5 5,stroke-width:2px;

    subgraph cluster_client["Enterprise Principal & Context"]
        N_ENTERPRISE["Enterprise Deployer<br/><small><i>Legal principal and economic sponsor</i></small>"]:::econ
        N_HUMAN_USER(("Human Task Delegator &amp; Overseer<br/><small><i>End user and mandatory human-in-the-loop supervisor</i></small>")):::gov
        N_IDP[["Enterprise Identity &amp; Auth (IdP)<br/><small><i>OAuth, OIDC, workload IAM, ephemeral tokens</i></small>"]]:::tech
        N_KNOWLEDGE_STORE[("Enterprise Semantic Knowledge Base<br/><small><i>Proprietary vector DBs, documents, embeddings</i></small>")]:::tech
    end

    subgraph cluster_product["Agent Runtime, Control & Audit"]
        N_AGENT("Agent Runtime<br/><small><i>Plan-act loop: reasoning, tool use, working and episodic state</i></small>"):::tech
        N_GUARDRAIL[["Policy &amp; Guardrail Kernel<br/><small><i>Least privilege, pre-execution authorisation, kill switch, scope limits</i></small>"]]:::gov
        N_AUDIT_STORE[("Sovereign Audit Ledger<br/><small><i>Tamper-evident WORM state and forensic store</i></small>")]:::tech
        N_OBSERVE("Observability &amp; Evals Engine<br/><small><i>Continuous evaluation, traces, cost telemetry</i></small>"):::tech
    end

    subgraph cluster_env["Execution, Harm & External Reliance"]
        N_THREAT_ACTOR{{"Adversaries &amp; Misuse Actors<br/><small><i>Cybercriminals, state actors, prompt-injection attackers, malicious tool publishers</i></small>"}}:::gov
        N_TOOL_GATEWAY[["Capability &amp; Tool Gateway<br/><small><i>Decoupled tool broker and context provider (MCP)</i></small>"]]:::tech
        N_TARGET_SYS["Target Systems &amp; Operational APIs<br/><small><i>Databases, production ERP, financial rails</i></small>"]:::tech
        N_AFFECTED_PARTY(("Affected Individuals &amp; Consumers<br/><small><i>Consumers, employees, citizens</i></small>")):::gov
        N_COURTS{{"Courts &amp; Dispute Resolution<br/><small><i>National and EU courts, arbitration, class-action mechanisms</i></small>"}}:::gov
        N_AUDITOR(["Conformity &amp; Certification Bodies<br/><small><i>EU notified bodies, ISO/IEC 42001 certifiers</i></small>"]):::gov
        N_INSURER["AI Risk Underwriter &amp; Insurer<br/><small><i>Algorithmic liability and cyber risk carriers</i></small>"]:::econ
    end

    %% Delegation & Action Logging (Present)
    N_ENTERPRISE -. "Grants, scopes &amp; revokes delegated authority (S5 to S2)" .-> N_IDP
    N_IDP -->|"A2E workload identity delegation (OAuth/OIDC)"| N_AGENT
    N_IDP -->|"Credential validation at call time" | N_TOOL_GATEWAY
    N_HUMAN_USER -. "Art. 14 human oversight &amp; kill switch" .-> N_AGENT
    N_AGENT -->|"Action proposals for pre-execution authorisation"| N_GUARDRAIL
    N_GUARDRAIL -. "Policy envelope &amp; runtime constraints (S3 to S1)" .-> N_AGENT
    N_GUARDRAIL -->|"Tamper-evident decision &amp; action trail (Art. 12)"| N_AUDIT_STORE

    %% Semantic Retrieval & Observability
    N_AGENT -->|"RAG semantic retrieval &amp; working context (CoALA)"| N_KNOWLEDGE_STORE
    N_AGENT -->|"Traces &amp; LLM evaluation metrics"| N_OBSERVE
    N_THREAT_ACTOR -. "Prompt injection, tool poisoning, credential abuse" .-> N_AGENT

    %% Execution, Harm & Assurance Reliance
    N_AGENT -->|"A2T tool calling &amp; context protocol (MCP / OpenAPI)"| N_TOOL_GATEWAY
    N_TOOL_GATEWAY -->|"Authenticated operations execution"| N_TARGET_SYS
    N_TARGET_SYS -->|"Direct impact &amp; real-world blast radius"| N_AFFECTED_PARTY
    N_ENTERPRISE -. "Vicarious liability for harm (respondeat superior)" .-> N_AFFECTED_PARTY
    N_AFFECTED_PARTY -. "Tort, statutory &amp; class claims" .-> N_COURTS
    N_COURTS == "Adjudicates liability &amp; orders redress" ==> N_ENTERPRISE
    N_AUDIT_STORE -->|"Forensic evidence for compliance verification"| N_AUDITOR
    N_OBSERVE -->|"Behavioural evaluation evidence"| N_AUDITOR
    N_AUDITOR -->|"Certification status &amp; scope as an underwriting basis"| N_INSURER
    N_INSURER -. "Underwriting gate: audit trail &amp; human oversight required" .-> N_ENTERPRISE
```

---

## 4. Model Mechanics & Walkthrough

### 1. What Today’s Stack Can Prove: Authority and Execution (`Type 1`)

The canonical model represents a clear **delegation and action-authorization chain**:

- `E_ENT_TO_IDP` delegates enterprise authority to `N_IDP`, which issues scoped workload credentials to `N_AGENT` (`E_IDP_TO_AGENT_A2E`) and validates them at call time in `N_TOOL_GATEWAY` (`E_IDP_TO_GATEWAY`).
- `E_USER_TO_AGENT_HITL` represents human oversight and kill-switch authority over `N_AGENT`.
- Before actuation (`E_AGENT_TO_GATEWAY_A2T` and `E_GATEWAY_TO_TARGET`), `N_AGENT` submits proposals via `E_AGENT_TO_GUARDRAIL` under `N_GUARDRAIL` constraints (`E_GUARDRAIL_TO_AGENT`), and `E_GUARDRAIL_TO_AUDIT` records the authorization decision in `N_AUDIT_STORE`.

Together, these pathways answer **who** held authority and **which** boundary allowed a tool call—an accountability chain analogous to `PROV-O` delegation. They do not record the underlying factual premises or versioned source context retrieved during reasoning. <!-- claim: C-PROV-01 -->

### 2. Where Epistemic Lineage Breaks: Flat Semantic Memory (`Type 3`)

In `model/ai_ecosystem.yaml`, `N_AGENT` grounds its working context via `E_AGENT_TO_KNOWLEDGE_RAG` into `N_KNOWLEDGE_STORE` (*Enterprise Semantic Knowledge Base*). Two structural facts stand out:

1. **Unverified retrieval mixing:** `N_KNOWLEDGE_STORE` (`epistemic_risk`) models flat vector retrieval that conflates asserted enterprise policy with unverified or stale chunks, lacking dataset boundaries, point-in-time snapshot identifiers, or belief-revision tracking.
2. **No knowledge-to-audit or knowledge-to-observer bridge:** In `F_ENTERPRISE`, `N_KNOWLEDGE_STORE` is treated solely as a resource of System 1 (`N_AGENT`), with zero edges to `N_AUDIT_STORE`, `N_GUARDRAIL`, or `N_OBSERVE`. While `E_AGENT_TO_OBSERVE` captures LLM traces and `E_GUARDRAIL_TO_AUDIT` captures action authorization (`provenance_scope`), neither guarantees immutable linkage to the exact dataset snapshot (`dcat:Distribution`) or inference justification (`CRMinf`) that caused `N_AGENT` to propose an action.

When `N_THREAT_ACTOR` injects poisoned instructions (`E_THREAT_TO_AGENT`) or an agent acts on a superseded policy document in `N_KNOWLEDGE_STORE`, the action can appear cleanly authorized under `N_IDP` and `N_GUARDRAIL` while resting on false or stale premises.

### 3. Downstream Assurance, Underwriting & Liability Consequences (`Type 1` & `Type 3`)

- **Assurance bottleneck:** `N_AUDITOR` relies on `E_AUDIT_TO_AUDITOR` and `E_OBSERVE_TO_AUDITOR` (`operational_evidence: asserted`, not `measured`). If `N_AUDIT_STORE` captures action logs without source-snapshot and reasoning lineage, an auditor can confirm that a guardrail rule existed—not why a compliant-looking agent produced a harmful decision.
- **Underwriting & tort exposure:** `N_INSURER` relies on `E_AUDITOR_TO_INSURER` to condition coverage via `E_INSURER_TO_ENT_GATE`, while `N_AFFECTED_PARTY` brings claims to `N_COURTS` (`E_AFFECTED_TO_COURTS_CLAIM`), which adjudicate liability against `N_ENTERPRISE` (`E_COURTS_TO_ENT_REDRESS`, `E_ENT_LIABILITY_AFFECTED`). An enterprise that cannot reconstruct *why* an agent acted is poorly positioned to defend reasonableness in court or satisfy post-incident insurer exclusions. <!-- claim: C-PROV-03 -->

---

## 5. Technical, Governance & Economic Tensions

| Tension Axis | Engaged Nodes & Edges | Structural & VSM Conflict |
| --- | --- | --- |
| **Authority Logging vs. Reasoning Lineage** | `E_IDP_TO_AGENT_A2E`, `E_GUARDRAIL_TO_AUDIT` vs. `E_AGENT_TO_KNOWLEDGE_RAG` | S2/S3 controls verify *permission to call a tool*, while S1 semantic memory supplies *premises for the call* without snapshot or truth-revision provenance. |
| **Compliance Records vs. Forensic Explainability** | `N_AUDIT_STORE` (`Art. 12`) vs. `E_AUDIT_TO_AUDITOR` | Statutory record-keeping logs actions and approvals, yet leaves auditors and courts unable to distinguish stale knowledge from model misbehavior or indirect injection. |
| **Underwriting Conditions vs. Evidence Reality** | `E_INSURER_TO_ENT_GATE`, `E_AUDITOR_TO_INSURER` vs. `E_OBSERVE_TO_AUDITOR` | Insurers price risk assuming audit trails support root-cause attribution, even though enterprise-operated telemetry (`asserted`) often lacks retrieval-level lineage. |

---

## 6. Model Audit & Feedback Trail

- **Entities Tested:** `N_ENTERPRISE`, `N_HUMAN_USER`, `N_IDP`, `N_AGENT`, `N_KNOWLEDGE_STORE`, `N_GUARDRAIL`, `N_AUDIT_STORE`, `N_OBSERVE`, `N_TOOL_GATEWAY`, `N_TARGET_SYS`, `N_AFFECTED_PARTY`, `N_AUDITOR`, `N_INSURER`, `N_COURTS`, `N_THREAT_ACTOR`.
- **Grounding & Evidence Limits:** Structural paths and `operational_evidence` annotations reflect `model/ai_ecosystem.yaml`. Whether specific enterprise platforms capture RAG chunk hashes or prompt lineage in practice is an implementation-level empirical question outside the macro-graph.
- **Ontological Gaps Identified:**
  - **Resolved via descriptive properties & view scope:** Enriched `N_KNOWLEDGE_STORE.properties` (`epistemic_risk`), `N_AUDIT_STORE.properties` (`provenance_scope`), `E_AGENT_TO_KNOWLEDGE_RAG.affects`, and added `N_AGENT` and `N_KNOWLEDGE_STORE` to `V_ASSURANCE.focus_nodes` so RAG lineage sits directly inside the continuing-assurance slice.
  - **Candidate `Type 2` refinement for future review:** `N_KNOWLEDGE_STORE` currently has degree 1 (`E_AGENT_TO_KNOWLEDGE_RAG`). If future inquiries examine enterprise knowledge curation or corpus-poisoning attacks directly, consider whether `N_ENTERPRISE` curation/governance of `N_KNOWLEDGE_STORE` or `N_THREAT_ACTOR` data poisoning against `N_KNOWLEDGE_STORE` warrants explicit canonical edges.
