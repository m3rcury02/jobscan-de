# Optexity: Outreach Dossier

Researched 2026-12-03 · Target: **founding team, no open India req** (the Founding AI Data Engineer (India) posting is closed) · Angle: **2-week paid sprint** · Proof point: **#4 LLM document extraction** · Fit: **moderate; public info is thin**

## Company Snapshot

- **What it does, in engineering terms:** browser automation that "turns any UI task into an
  API". You record a workflow with a Chrome extension, it generates a deterministic automation,
  LLMs locate elements and extract structured data, and the automation runs through a REST
  API. Their focus is portals with no API: payer portals, legacy EHR screens, prior
  authorization.
  Sources: [optexity.com](https://optexity.com/),
  [GitHub README](https://github.com/Optexity/optexity),
  [blog: where APIs stop](https://optexity.com/blog/healthcare-workflow-automation-where-it-works-and-how-to-build-it)
- **Newer positioning:** a "product-driven research lab building clinical reasoning and computer
  use models", deployed inside clinics and collecting "proprietary clinical reasoning
  trajectories from practicing physicians" (from Optexity's text on the Pear VC board).
  Source: [Pear VC job board](https://jobs.ashbyhq.com/pear-vc)
- **Stage:** raised $4M (homepage). "A small, fast-moving founding team" (Pear VC board text).
  Headcount: Unknown from public sources.
- **Hiring signal:** the India data role from your pipeline is no longer on the board. Open
  Optexity roles are a US Growth & Strategy Lead and a Clinical Physician. The careers page
  (`optexity.notion.site/optexity-careers`) returns "page couldn't be found". The public
  contact is `founders@optexity.com` (homepage).

## Verified Stack & Signals

| Signal | Evidence | Source |
|---|---|---|
| Python 3.11+, published to PyPI as `optexity` | README install steps | [GitHub](https://github.com/Optexity/optexity) |
| LLM-based structured extraction from web pages | README "Data Extraction" feature | [GitHub](https://github.com/Optexity/optexity) |
| Gemini on Vertex for the standard LLM tier | commit #262 (2026-11-17) moves the tier to gemini-3.8-flash | [GitHub](https://github.com/Optexity/optexity) |
| SOC2-style supply-chain controls | uv lockfile + age-gating, uv-audit pre-push hook, CycloneDX SBOM (PR #99) | [GitHub](https://github.com/Optexity/optexity) |
| Actively maintained | commits as recent as 2026-11-17; PR numbers past #262 | [GitHub](https://github.com/Optexity/optexity) |
| Healthcare EHR integration customer | Nanonets case study | [blog](https://optexity.com/blog/how-nanonets-unlocked-universal-ehr-integration-with-optexity) |
| Data storage / pipeline stack | Unknown from public sources | — |

## Engineering Angle

**Likely near-term bottlenecks** (all `[inferred from the homepage, README and Pear board text]`,
none stated outright):
1. Extraction correctness on legacy EHR/payer screens, where a wrong field has real
   consequences.
2. A data pipeline for the clinical reasoning trajectories they say they collect, which was
   probably what the closed Founding AI Data Engineer role was for.
3. HIPAA constraints on any data an outsider touches.

**Proof point match:** #4 LLM document extraction. It's the same core problem as their README's
extraction feature: unstructured input, structured fields, a measured field-level accuracy
(94% across ~12,000 docs/month).

**Angle: 2-week paid sprint.** There's no open req and the company is founding-stage
($4M), so a scoped, paid trial is the cheapest way for them to say yes.

**Sprint scope to propose** (yours to adjust): a field-level accuracy eval for one extraction
workflow (a golden set, per-field precision/accuracy, and a CI gate that fails on regression)
on synthetic or public data, so no PHI. This reuses the pattern of your #6 `retrieval-gate`.
Whether their repo already has an eval harness: Unknown. Check before sending.

## Risk / Unknowns

- **Thin public info.** Team size, data stack, whether they still want a data engineer at
  all, and whether they hire in India after closing the role: all Unknown.
- **Focus may have moved.** The "research lab / clinical reasoning models" positioning differs
  from the homepage's "browser automation" pitch; the company may be mid-pivot.
- **Healthcare data:** any sprint has to avoid PHI. Offer synthetic data up front (the draft
  does this).
- **Domain gap:** your extraction work was logistics documents, not clinical ones.

## Outreach Draft

```
[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI] Your LLM-based data extraction feature is close to work I've shipped.
I built an LLM-based extraction service for inbound packing slips and bills of lading that replaced manual data entry in a warehouse management system.
It processed ~12,000 documents a month at 94% field-level accuracy.
Would a 2-week paid sprint help: a field-level accuracy eval for one healthcare portal workflow, on synthetic data? I can send a one-page scope.
```

_Draft audit (2026-12-03, `outreach/audit_drafts.py` plus a manual read): 4 lines; 79 words, 69 without the placeholder, leaving ~25 words for your observation; every figure traces to CLAUDE.md proof point #4; no banned phrases._
