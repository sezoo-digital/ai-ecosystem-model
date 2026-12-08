---
id: inquiry-claim-evidence
title: Evidence Grounding for Inquiry Claims
sidebar_label: Claim-Evidence Grounding
sidebar_position: 4
---

# Evidence grounding for inquiry claims

The AI Ecosystem Model describes how the ecosystem is structured, not whether every part works in practice. Just because a path exists in the graph does not mean a rule is legally enforceable, a control works reliably, or a real-world outcome actually happened.

The inquiry protocol's **Type 1 / Type 2 / Type 3** classification remains the main authority for interpreting findings. The **claim ledger** described on this page is an **optional** helper for tracing where individual conclusions come from—it is not a new layer of the model and not a truth score.

## How to record a claim

Authors may add a `claim_evidence` block to a document's YAML front matter for a small number of important conclusions:

```yaml
claim_evidence:
  - id: C-01
    classification: derived
    model_refs: [E_AGENT_TO_GATEWAY_A2T]
    assumptions:
      - Relevant target operations are mediated by the gateway.
```

Then place `<!-- claim: C-01 -->` immediately after the paragraph or bullet point that states that conclusion. Keep claim IDs stable within an inquiry if you edit the text later.

## Claim classifications

Each entry in `claim_evidence` must use one of four categories:

- **`represented`** — The cited model elements directly state this relationship.
- **`derived`** — The conclusion takes a reasoning step beyond what the graph explicitly encodes. Requires `assumptions` explaining that step.
- **`externally-evidenced`** — The claim rests on real-world legal or empirical facts outside the model. Requires `sources` containing URLs; reviewers still need to check that those sources are reliable, current, and relevant.
- **`unverified`** — The point remains unresolved. Requires `limitations` explaining what is uncertain or missing.

## What the automated checks cover (and what they don't)

`model_refs` can list canonical model IDs (`N_`, `E_`, `L_`, `F_`, or `V_` identifiers). The automated checker verifies structure and existence only—it confirms that each ID exists in `model/ai_ecosystem.yaml`, required fields are present, and each claim matches one comment anchor in the body.

It **does not** judge whether the reasoning or evidence is sound:
- A `represented` claim can still misapply a real model ID.
- A `derived` claim can still rest on a false assumption.
- The checker does not read the surrounding prose, verify external URLs, check legal jurisdictions, check whether facts are up to date, or verify that every major claim in the document has been tagged.

Human reviewers remain responsible for all of those judgments.

## Opt-in rollout and local validation

The main build pipeline runs claim-ledger validation automatically right after the existing canonical reference checks. Existing inquiries without `claim_evidence` continue to pass unchanged. Adding claim entries is intentionally optional: expand them where reviewers find them useful rather than forcing a backfill across older pages.

To validate locally, run:

```sh
python scripts/validate_inquiry_claims.py model/ai_ecosystem.yaml docs/inquiries/*.md
python -m unittest discover -s tests -p 'test_*.py'
```

## What reviewers should watch for

A helpful sanity check when reviewing an inquiry is to ask whether a valid chain of nodes and edges is being presented as proof that a mechanism actually executes, operates independently, carries legal authority, or produces a real-world effect.

For example, the edge `E_OBSERVE_TO_AUDITOR` shows that an evidence flow exists from observability tooling to an auditor—it does **not** prove that the evidence is complete, independently generated, or strong enough for certification.
