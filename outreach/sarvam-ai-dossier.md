# Sarvam AI: Outreach Dossier

Researched 2026-12-03 · Target: **Software Engineer / Senior Software Engineer – Data Infrastructure** (2–5 yrs) · Angle: **full-time** · Proof point: **#2 Reconciliation** · Fit: **strong on pipelines/Kafka/on-call, gap on ClickHouse**

## Company Snapshot

- **What it does, in engineering terms:** speech-to-text, text-to-speech, translation and
  document parsing models and APIs across 22 Indian languages, plus voice, content, document
  and work agents built on top of them.
  Source: [sarvam.ai](https://www.sarvam.ai/)
- **What the hiring team does:** the Data Platform team runs the central data infrastructure
  every product uses: event ingestion, streaming, the analytical warehouse, transformations,
  access control and audit. Products emit "events, model traces, evals and billing data" and
  read them back.
  Source: [JD](https://jobs.ashbyhq.com/sarvam/98a3eeee-68b8-4555-bdc6-3dd683980343)
- **Stage:** 41 open roles on Ashby (13 Engineering, 5 Security Engineering, 4 Infrastructure),
  so scaling fast. Funding and headcount: Unknown from the sources inspected.
  Source: [Ashby API](https://api.ashbyhq.com/posting-api/job-board/sarvam)
- **Posting:** published 2026-11-11, full-time, Bengaluru.

## Verified Stack & Signals

From the JD unless marked. Source: [JD](https://jobs.ashbyhq.com/sarvam/98a3eeee-68b8-4555-bdc6-3dd683980343)

| Area | What they use / state |
|---|---|
| Languages | Go, Python ("Good at Go, or good at Python") |
| Streaming | Kafka; Avro; nice-to-have MSK, Kafka Connect, schema registry |
| Warehouse | ClickHouse Cloud: sorting keys, partitions, materialized views, TTL, per-tenant isolation |
| Transform / orchestrate | dbt, Airflow |
| Infra | Kubernetes, Terraform, Helm, AWS |
| Observability | metrics, traces, alerts; nice-to-have OpenTelemetry, Langfuse, eval pipelines |
| CDC | "CDC from product databases" is listed under responsibilities |

## Engineering Angle

**Likely near-term bottlenecks (quoting the JD):**
1. Ingestion latency and safety: land product events in ClickHouse "within seconds", with
   schema validation, rate limits and dead-letter handling.
2. Re-runnable pipelines: "sync and backfill jobs that are safe to re-run".
3. Data disputes: the JD names "a late source, a number that doesn't match or a query that has
   slowed down" as typical incoming problems.
4. Cost and tenancy: attribute warehouse cost to the team that spent it; per-tenant isolation.

**Proof point match:** #2 Reconciliation answers bottleneck 3 directly, in their own words:
a daily job built to find numbers that don't match, with an outcome metric (tickets down 30%).
#1 CDC lakehouse (Kafka consumer, dedup, MERGE) covers their "Kafka or OLAP" must-have and is
the obvious follow-up in the chat. #5 on-call for 30+ DAGs matches "be on call … write the RCA".

**Angle: full-time.** It's a live full-time platform req with on-call ownership at a company
hiring 40+ roles; a paid-sprint pitch would only add friction.

## Risk / Unknowns

- **ClickHouse: no experience in your packet.** It's their warehouse and a must-have-or-Kafka
  item. Be ready to say how a columnar MergeTree differs from Iceberg/Snowflake, as the JD
  asks.
- Avro, schema registry, Terraform, Helm: not in your packet.
- Title says "Senior", but the experience band is 2–5 years, so you're in band.
- Who leads the Data Platform team: Unknown from public sources.

## Outreach Draft

```
[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI] Your Data Infrastructure post then listed "a number that doesn't match" as routine work, a problem I've owned.
I designed and owned a daily PySpark-on-EMR reconciliation in Airflow, comparing ~40M SKU-location rows of warehouse stock against cycle counts and client ERP feeds.
Ops used its variance report for recounts, and client-raised discrepancy tickets fell 30% in two quarters.
Worth a 15-minute technical chat about the role?
```

_Draft audit (2026-12-03, `outreach/audit_drafts.py` plus a manual read): 4 lines; 76 words, 66 without the placeholder, leaving ~28 words for your observation; every figure traces to CLAUDE.md proof point #2; no banned phrases._
