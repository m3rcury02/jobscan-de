# Fam (FamPay): Outreach Dossier

Researched 2026-12-03 · Target: **Data Engineer (SDE 2)** · Angle: **full-time** · Proof point: **#1 CDC lakehouse** · Fit: **strong on stack, stretch on years**

## Company Snapshot

- **What it does, in engineering terms:** a consumer payments app (UPI and a card, "FamCard")
  for users aged 11 and up. The data team runs an in-house lakehouse it calls **Alchemy**,
  fed by CDC from production databases.
  Source: [JD](https://jobs.lever.co/fampay/01750a61-a53b-433f-8d8c-bfb5a18417f8)
- **Stage:** founded 2019; investors named in the JD are Elevation Capital, Y Combinator,
  Peak XV, Venture Highway and Global Founders Capital. Funding round and headcount: Unknown
  from public sources.
- **Hiring signal:** 11 open roles on Lever, 1 of them on the Data team (this one).
  This posting went up 2026-08-21 and is still open after ~3.5 months.
  Source: [Lever API](https://api.lever.co/v0/postings/fampay?mode=json)

## Verified Stack & Signals

All from the JD's "Our Tech Stack" section unless marked.
Source: [JD](https://jobs.lever.co/fampay/01750a61-a53b-433f-8d8c-bfb5a18417f8)

| Area | What they use |
|---|---|
| Ingestion & CDC | OLake and PeerDB for near-real-time sync into Alchemy; Debezium/Kafka for CDC-heavy cases |
| Lakehouse | Alchemy on Apache Iceberg, S3, AWS Glue Catalog |
| Compute | PySpark on EMR/EKS; Flink and Spark Structured Streaming |
| Streaming | MSK / Kafka for ingestion, CDC propagation, replay, backfills |
| Query & serving | Trino over Iceberg; ClickHouse for real-time dashboards |
| Orchestration | Airflow (incl. "DQ/reconciliation DAGs, backfills"); Temporal in ingestion services |
| Quality & governance | DQ checks, freshness/SLA monitoring, "source-to-lake reconciliation", dedup, schema evolution, OpenMetadata lineage |
| Infra | AWS (S3, EKS, EMR, MSK), Kubernetes, Terraform, GitLab/GitHub Actions, Grafana/CloudWatch |
| BI | Metabase, Superset, Tableau, PowerBI |

- Engineering blog `tech.fampay.in` exists, but it returned HTTP 405 to the scraper and a
  site search returned no indexed posts. Contents: Unknown from public sources.

## Engineering Angle

**Likely near-term bottlenecks (stated in the JD):**
1. Latency: the role exists to move them "toward a world of sub-minute data latency and
   unified batch/streaming compute".
2. CDC correctness at that latency: "manage complex CDC flows", dedup, schema evolution.
3. Trust in numbers: reconciliation DAGs and source-to-lake reconciliation are named
   explicitly.

**Proof point match:** #1 CDC lakehouse is close to a one-to-one stack match (Debezium + MSK →
Iceberg on S3) and covers the part that gets harder as latency drops: the consumer,
dedup and MERGE layer. #2 Reconciliation is the backup for a follow-up conversation; it maps
to their "DQ/reconciliation DAGs".

**Angle: full-time.** There's a live full-time req, and a regulated payments company won't
give an outsider production CDC access for a 2-week sprint.

**Honest framing:** your result was T+1 to under 10 minutes, not sub-minute. The draft
presents sub-minute as the next problem rather than one you've already solved.

## Risk / Unknowns

- **Years: stretch.** The JD asks for 3–5 years; you have 2+. Expect a screen-out at the
  resume stage, which is why a direct note to an engineer is worth more here than an ATS apply.
- **Gaps against the JD:** Flink, Trino, ClickHouse, Temporal, OLake/PeerDB, Terraform: none
  are in your packet. Go/Java/Scala is listed as a plus, and you have Java and Go.
- **Who to write to:** the data team lead or hiring manager is Unknown from public sources.
  Find them on LinkedIn; don't guess an email address.
- Team size, funding stage, and why the req has been open since August: Unknown.

## Outreach Draft

```
[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI] That sent me to your SDE 2 data role, whose CDC-into-Iceberg stack is close to what I ran in production.
I owned the consumer, dedup and MERGE layer of a Debezium + MSK pipeline streaming 6 sharded Postgres databases into Iceberg on S3.
It took inventory dashboards from T+1 batch to under 10 minutes; pushing that toward your sub-minute target is the problem I want next.
Open to a 15-minute technical chat this week or next?
```

_Draft audit (2026-12-03, `outreach/audit_drafts.py` plus a manual read): 4 lines; 86 words, 76 without the placeholder, leaving ~18 words for your observation; every figure traces to CLAUDE.md proof point #1; no banned phrases._
