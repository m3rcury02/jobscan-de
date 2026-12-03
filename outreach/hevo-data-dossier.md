# Hevo Data: Outreach Dossier

Researched 2026-12-03 · Target: **Customer Data Engineer** (Sales Engineering team, 2–4 yrs) · Angle: **full-time** · Proof point: **#1 CDC lakehouse** · Fit: **strong technically, but it's a customer-facing presales job**

## Company Snapshot

- **What it does, in engineering terms:** a managed, no-code ELT platform. It replicates
  databases (PostgreSQL by default through logical replication slots), SaaS APIs and files
  into warehouses such as Snowflake and BigQuery, with transformations and monitoring on top.
  Sources: [hevodata.com](https://hevodata.com/),
  [Postgres source docs](https://docs.hevodata.com/sources/dbfs/databases/postgresql/),
  [pipeline setup docs](https://docs.hevodata.com/getting-started/creating-your-first-pipeline/creating-database-pipeline/)
- **Stage:** "$42 Mil" total funding from Sequoia India, Qualgro and Chiratae (per the SDE II JD).
  42 open roles on Lever: 10 Backend, 7 TAM, 3 Sales Engineering.
  Sources: [SDE II JD](https://jobs.lever.co/hevodata/53987105-3d28-42b1-9132-3672abcef2aa),
  [Lever API](https://api.lever.co/v0/postings/hevodata?mode=json)
- **The target role is presales:** you'd run technical discovery and live demos, build POCs
  (Postgres/MySQL/Salesforce into Snowflake/BigQuery), and often be "the sole technical person
  on the call" with Heads of Data in the US, Europe and ANZ. Posted 2026-11-26.
  Source: [JD](https://jobs.lever.co/hevodata/ac91f4b5-76a8-45a3-bed2-41859dc64d17)

## Verified Stack & Signals

| Signal | Evidence | Source |
|---|---|---|
| Backend is Java + Kubernetes | "Our stack is primarily Java and Kubernetes" | [Autonomous Connectors TLM JD](https://jobs.lever.co/hevodata/c6b90bb1-d645-4bb5-9f87-44aec3dd2783) |
| Postgres CDC via logical replication | default pipeline mode; Hevo creates a replication slot in the source | [docs](https://docs.hevodata.com/sources/dbfs/databases/postgresql/) |
| Replication slots are a known failure mode | dedicated troubleshooting page for slot errors | [docs](https://docs.hevodata.com/sources/dbfs/databases/postgresql/troubleshooting-postgresql/errors-post-pipeline-creation/replication-slot-errs/) |
| Building an AI agent that builds and repairs connectors | "an AI system that creates data connectors by itself and keeps them working by itself" | [TLM JD](https://jobs.lever.co/hevodata/c6b90bb1-d645-4bb5-9f87-44aec3dd2783) |
| Customer stacks the SE must know | Postgres, CDC, Kafka, dbt, Snowflake, BigQuery, Redshift, Airflow | [JD](https://jobs.lever.co/hevodata/ac91f4b5-76a8-45a3-bed2-41859dc64d17) |
| Source count is inconsistent | JD: "150+ sources"; homepage: "210+" | JD vs [homepage](https://hevodata.com/) |

## Engineering Angle

**Likely near-term bottlenecks:**
1. Presales capacity for global deals: 3 open SE roles, and this one explicitly has no senior
   SE as backup (JD).
2. Connector maintenance burden: the TLM JD's central questions are "How do we know a generated
   connector is correct?" and "How do we ensure that a model upgrade does not silently degrade
   hundreds of connectors?"

**Proof point match:** #1 CDC lakehouse. The SE JD says "Everything you know about Postgres,
CDC, Kafka, dbt, Snowflake … gets used every day", and you've run exactly that chain in
production: Postgres → Debezium → MSK → Iceberg, with dbt/Snowflake downstream (packet SYS-J).

**Plan B (no open req yet):** the Autonomous Connectors team "will hire 2 to 3 engineers
over the next year". Your #6 `retrieval-gate` (a CI gate that fails a PR when quality drops)
is a direct answer to their "model upgrade silently degrades connectors" question. That
team's stack is Java, which you have.

**Angle: full-time.** The req is full-time and customer-facing, and presales work can't be
scoped as a 2-week outsider sprint.

## Risk / Unknowns

- **Career direction. Decide this first.** This is a sales-engineering role (Lever team:
  "Sales Engineering", department: "Sales"), not a pipeline-building role. The pipeline's
  93 fit score keyed on the tools listed and missed that.
- **Communication is "non-negotiable"** per the JD: live demos to US/EU data leaders.
- Customer-facing time zones (North America, Europe) imply evening calls: Unknown from public
  sources.
- Hiring manager: Unknown from public sources.

## Outreach Draft

```
[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI] Your Customer Data Engineer post asks for Postgres, CDC, Kafka, dbt and Snowflake, the stack I ran in production.
I owned the consumer, dedup and MERGE layer of a Debezium + Kafka (MSK) pipeline from 6 tenant-sharded Postgres databases into Iceberg on S3.
It cut dashboard freshness from T+1 batch to under 10 minutes, so I can walk a customer's data team through CDC trade-offs from experience.
Open to a 15-minute chat about the role?
```

_Draft audit (2026-12-03, `outreach/audit_drafts.py` plus a manual read): 4 lines; 85 words, 75 without the placeholder, leaving ~19 words for your observation; every figure traces to CLAUDE.md proof point #1; no banned phrases._
