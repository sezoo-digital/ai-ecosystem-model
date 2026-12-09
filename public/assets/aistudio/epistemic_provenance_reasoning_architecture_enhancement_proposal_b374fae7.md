# Enhancement Proposal: Integrating Epistemic Provenance & Reasoning Auditability into the AI Ecosystem Model

**Target Repository:** AI Ecosystem Governance, Economic & Architecture Model
**Inspired By:** Vlad Radziuk (*Modelling Reasoning in RDF: 7 Questions About Knowledge Acquisition*) & Animesh Kumar (CRMinf, PROV-O, and DCAT synthesis)  

---

## Reviewer Verification Mandate (Read Before Acting)

> **Important Note for the AI Studio Reviewer:**  
> This document proposes structural refinements across schema, model instance, and inquiry analysis layers. **Do not blindly apply these changes.** Before modifying any repository files, inspect the actual codebase in your workspace—including `ai_ecosystem_schema.yaml`, `ai_ecosystem.yaml`, validation scripts (e.g., `analyze_ecosystem.py` or JSON Schema validators), and existing inquiry files—to verify:
> 
> 1. Whether any proposed properties or enum values already exist under different names or break existing validation/rendering pipelines.
> 2. Whether any proposed changes are valid given other changes to the model that may not be known to the proposer.
> 3. Whether proposed additions adhere strictly to the repository's **Descriptive ("Warts and All") Stance** (i.e., modelling empirical reality rather than idealized aspirations) and avoid unnecessary graph bloat.
> 4. How downstream Mermaid generators, Docusaurus frontmatter parsers, or static analysis scripts consume edge and node metadata.

---

## 1. Strategic Rationale: Why Borrow These Patterns?

Our current AI Ecosystem Model excels at **macro-systemic topology**: mapping value chains, capital flows, protocol planes (`mip`, `a2e`, `a2t`, `a2a`), statutory mandates, and Stafford Beer's Viable System Model (VSM) feedback loops across organizational boundaries.

However, examining Radziuk's synthesis of **CRMinf** (argumentation and inference), **PROV-O** (accountability and delegation), and **DCAT** (data lineage) highlights two productive opportunities without turning our property graph into an unwieldy triple store:

1. **Meta-Model Epistemic Rigour (`ai_ecosystem_schema.yaml` & `ai_ecosystem.yaml`):**  
   In regulatory and market analysis, "truth" is rarely binary or static. Governments announce prospective legislation (such as Australia's November 2026 frontier AI safety proposals), standards bodies draft voluntary rules, and industry claims are contested. Representing a relationship solely as `binding` versus *absent* forces a false binary. Separating a **claim** (an edge or node assertion) from its **epistemic status** (`normative_status`, `confidence`, `as_of`, `sources`) keeps the graph empirically honest over time.
2. **Micro-Epistemic Anatomy Inside Enterprise Nodes (`N_KNOWLEDGE_STORE`, `N_AGENT`, `N_AUDIT_STORE`, `N_OBSERVE`):**  
   Currently, `N_KNOWLEDGE_STORE` (*Enterprise Semantic Knowledge Base*) is modelled as a passive S1 resource (`E_AGENT_TO_KNOWLEDGE_RAG`), and `N_AUDIT_STORE` captures action logs (`E_GUARDRAIL_TO_AUDIT`). In real-world enterprise deployments, flat vector RAG without source lineage or belief-revision tracking forces agents to act on unverified claims (*"I just know it"*), while action logs without reasoning lineage fail to satisfy `N_AUDITOR` (`V_ASSURANCE`) and `N_INSURER` underwriting gates (`E_INSURER_TO_ENT_GATE`).

---

## 2. Step-by-Step Design & Proposed Implementation

Below are four scoped enhancements ordered from lowest schema impact to deeper analytical extensions. Each step includes its rationale, design pattern, proposed implementation, and specific repository checks for the reviewer.

---

### Step 1: Standardize Epistemic Metadata on Prospective & Contested Edges

#### Reason

Government announcements and early industry standards often describe *prospective* mechanisms rather than active enforcement. In the model, edges support `normative_status` (`binding`, `voluntary_standard`, `practice`, `contractual`), `jurisdictions`, and `sources`, while `confidence` appears on select nodes. Extending lightweight epistemic tracking to edges prevents prospective policies or contested practices from being mistaken for settled empirical mechanisms, and creates an auditable trail when reality changes.

#### Design Approach (Borrowed Pattern: CRMinf `Belief` vs. Timestamped `Belief Value`)

* Treat each edge `id` as a persistent proposition (`Belief`), and attach non-destructive metadata (`normative_status`, `confidence`, `as_of`, `sources`) to represent its current empirical standing (`Belief Value`).
* Avoid duplicating edges for every historical state; instead, use `normative_status: proposed` (or `contested`) alongside `as_of` and `sources` when tracking announced-but-unenacted regimes, updating the status in place with a new `as_of` date once legislation commences.

#### Proposed Implementation

1. **Schema (`ai_ecosystem_schema.yaml`):**
   * Verify the `normative_status` enum on edges. If `proposed` is not present, consider adding `proposed` to `[binding, voluntary_standard, practice, contractual, proposed]`.
   * Ensure `confidence` (`high`, `medium`, `low`) and `as_of` (ISO date `YYYY-MM-DD`) are permitted optional properties on edge objects (mirroring node-level `confidence` and metadata `as_of`).
2. **Instance (`ai_ecosystem.yaml`):**
   * Keep active statutory edges scoped strictly to enacted jurisdictions (e.g., `E_LAB_TO_REG_INCIDENT` with `jurisdictions: [eu]`, `normative_status: binding`).
   * Only add prospective edges (such as a future Australian statutory reporting edge) if an inquiry explicitly requires tracking a legislated pipeline—and tag them `normative_status: proposed`, `confidence: low`, with the official announcement URL in `sources`.

#### Reviewer Verification Checklist

- [ ] Inspect `ai_ecosystem_schema.yaml` (or `schema/ai_ecosystem.json`) to check exact enum definitions for `normative_status` and `confidence`.
- [ ] Run the repository's schema validation script (e.g., `analyze_ecosystem.py` or `jsonschema` CLI) to confirm whether adding `proposed` or edge-level `as_of` affects any downstream filtering, view rendering, or linting rules.
- [ ] Confirm whether project maintainers prefer keeping `proposed` policy mechanisms completely out of `ai_ecosystem.yaml` (documenting them strictly as `Type 3` real-world absences in inquiry Markdown files) rather than tagging them `normative_status: proposed`.

---

### Step 2: Enforce Strict Layer Isolation Between Asserted Graph and Analytical Projections

#### Reason

As new domains, regional frames, and inquiry analyses are added to the repository, mixing raw empirical assertions with derived analytical views or speculative scenarios risks "graph explosion" and degrades structural clarity.

#### Design Approach (Borrowed Pattern: Named Graphs — Asserted vs. Inferred Triples)

* Maintain a hard architectural boundary between **Asserted Empirical Topology** (`clusters`, `nodes`, `edges` in `ai_ecosystem.yaml`) and **Analytical Projections / Derived Reasoning** (`loops`, `frames`, `views` in `ai_ecosystem.yaml`, plus standalone `inq-*.md` artifacts).
* Apply Radziuk's pruning rule: *"Put something in the graph only if you will reason over it."* Do not add new nodes or edges merely to illustrate a one-off narrative point unless they participate in multiple views, feedback loops, or VSM control paths.

#### Proposed Implementation

1. **Repository Conventions (`CONTRIBUTING.md` or Inquiry Protocol):**
   * Codify a pull-request check requiring every new node or edge in `ai_ecosystem.yaml` to justify: (a) empirical existence today, and (b) participation in at least one `view` or `frame`.
   * Keep scenario testing ("what if Australia enacts X?" or "what if cryptographic AI-BOMs mature?") inside `inq-*.md` Mermaid diagrams (styled with `:::tension` dashed lines) rather than committing unverified edges into `ai_ecosystem.yaml`.

#### Reviewer Verification Checklist

- [ ] Check existing `CONTRIBUTING.md`, `inquiry_protocol.md`, and `scripts/` in the GitHub repo to see what governance rules or automated checks already enforce graph minimalism.
- [ ] Audit `ai_ecosystem.yaml` for any orphan nodes or edges that do not appear in any `view` or `frame`.

---

### Step 3: Enrich `N_KNOWLEDGE_STORE` and `E_AGENT_TO_KNOWLEDGE_RAG` with Data Lineage Semantics

#### Reason

In the model instance`(YAML file), `N_KNOWLEDGE_STORE` describes enterprise vector databases and documents (`coala_memory_type: "Semantic memory (factual and document knowledge)"`), connected to `N_AGENT` via `E_AGENT_TO_KNOWLEDGE_RAG`. However, vector similarity retrieval without source boundaries, versioned snapshots, or belief-revision tracking is a primary driver of enterprise AI hallucinations, stale policy execution, and downstream tort/regulatory liability (`E_ENT_LIABILITY_AFFECTED`).

#### Design Approach (Borrowed Pattern: DCAT 3-Layer Source Lineage & CRMinf Truth Revision)

* Capture the distinction between **storage mechanics** (embeddings/chunks) and **epistemic lineage**:
  1. **Access Point (`dcat:DataService`):** Which API/connector served the context.
  2. **Dataset (`dcat:Dataset`):** What authoritative corpus or domain boundary the knowledge belongs to (including classification/export-control tags).
  3. **Snapshot (`dcat:Distribution`):** Which point-in-time version was retrieved, preventing superseded policies from silently overriding current ones.

#### Proposed Implementation

1. **Instance (`ai_ecosystem.yaml` — `N_KNOWLEDGE_STORE` & `E_AGENT_TO_KNOWLEDGE_RAG`):**
   * Enrich `N_KNOWLEDGE_STORE.properties` to explicitly note the epistemic vulnerability of flat vector stores versus lineage-tracked knowledge graphs:
     
     ```yaml
     properties:
       coala_memory_type: "Semantic memory (factual and document knowledge)"
       epistemic_risk: "Flat vector retrieval conflates asserted facts with unverified claims and lacks snapshot/dataset lineage (DCAT) or belief-revision tracking (CRMinf)"
     ```
   * Update `E_AGENT_TO_KNOWLEDGE_RAG.affects` from `"agent working-context grounding"` to `"agent working-context grounding and epistemic validity"`.

#### Reviewer Verification Checklist

- [ ] Inspect `N_KNOWLEDGE_STORE` and `E_AGENT_TO_KNOWLEDGE_RAG` in `ai_ecosystem.yaml` to ensure property naming matches the style and conciseness of neighboring nodes in `cluster_client`.
- [ ] Verify whether `schema/ai_ecosystem.json` restricts `properties` keys on `data_store` nodes or allows arbitrary descriptive key-value strings.

---

### Step 4: Connect Reasoning Provenance to Audit & Underwriting Gates (`N_AUDIT_STORE`, `N_OBSERVE`, `V_ASSURANCE`)

#### Reason

In the `V_ASSURANCE` view, `N_AUDITOR` relies on `N_AUDIT_STORE` (`E_AUDIT_TO_AUDITOR`) and `N_OBSERVE` (`E_OBSERVE_TO_AUDITOR`) to certify `N_ENTERPRISE`, which in turn underpins `N_INSURER` underwriting (`E_AUDITOR_TO_INSURER`, `E_INSURER_TO_ENT_GATE`). Today, `N_AUDIT_STORE` emphasizes action/decision logging (`Art. 12`), and `N_IDP` handles actor delegation (`E_IDP_TO_AGENT_A2E`). Yet when an autonomous agent causes harm, auditors and insurers need to trace **both**:

* **Who delegated authority** (`PROV-O`: `Human User` $\rightarrow$ `IdP` $\rightarrow$ `Agent` $\rightarrow$ `Tool Gateway`), and
* **Why the agent believed the action was valid** (`CRMinf`: which data snapshot, retrieved proposition, and guardrail/business rule produced the decision).

#### Design Approach (Borrowed Pattern: PROV-O Delegation + CRMinf Inference Logic Trace)

* Pair `PROV-O` accountability chains (already partially modelled via `N_IDP` and `N_GUARDRAIL`) with `CRMinf` reasoning provenance inside `N_AUDIT_STORE` and `N_OBSERVE` descriptions, and frame a dedicated inquiry exploring agent reasoning auditability.

#### Proposed Implementation

1. **Instance (`ai_ecosystem.yaml` — `N_AUDIT_STORE` & `V_ASSURANCE`):**
   * Refine `N_AUDIT_STORE.properties` to capture both delegation and reasoning lineage:
     
     ```yaml
     properties:
       compliance: "Art. 12 record-keeping"
       provenance_scope: "Captures delegation chain (PROV-O via IdP) and action authorisation (Guardrail); frequently lacks reasoning/source-snapshot lineage (CRMinf/DCAT) from RAG"
     ```
2. **New Sense-Making Inquiry (`inq-agent-reasoning-provenance.md`):**
   * Author a new inquiry under the `V_ASSURANCE` and `V_LIABILITY` views examining: *"Can an enterprise prove why an autonomous agent acted—and satisfy auditors and insurers—when semantic memory lacks provenance and belief-revision tracking?"*

#### Reviewer Verification Checklist

- [ ] Review all existing files in the repository's `inquiries/` (or `docs/`) directory to ensure the proposed inquiry topic does not duplicate an existing inquiry.
- [ ] Check `V_ASSURANCE` in `ai_ecosystem.yaml` to see if `N_KNOWLEDGE_STORE` should be added to `focus_nodes` so that RAG lineage gaps are visible when rendering the continuing-assurance view.
- [ ] Confirm that all Mermaid diagrams and YAML frontmatter in any newly drafted inquiry pass the repo's build/CI checks.

---

## 3. Summary Decision Matrix for the Reviewer

| Step                           | Target Files                                                          | Change Type            | Risk Level                  | Recommended First Action in AI Studio                                    |
|:------------------------------ |:--------------------------------------------------------------------- |:---------------------- |:--------------------------- |:------------------------------------------------------------------------ |
| **1. Edge Epistemic Metadata** | `ai_ecosystem_schema.yaml`, `ai_ecosystem.yaml`                       | Schema + Instance      | Medium (affects validation) | Inspect schema constraints & test validator script before editing enums. |
| **2. Layer Isolation Rules**   | `CONTRIBUTING.md` / `inquiry_protocol.md`                             | Governance / Docs      | Low                         | Check existing PR guidelines and run orphan-node/edge check on YAML.     |
| **3. RAG Lineage Semantics**   | `ai_ecosystem.yaml` (`N_KNOWLEDGE_STORE`)                             | Descriptive Property   | Low                         | Verify `additionalProperties` handling on node `properties` in schema.   |
| **4. Reasoning Auditability**  | `ai_ecosystem.yaml` (`N_AUDIT_STORE`, `V_ASSURANCE`) + new `inq-*.md` | Property + New Inquiry | Low                         | List existing inquiry files and check `V_ASSURANCE` `focus_nodes`.       |