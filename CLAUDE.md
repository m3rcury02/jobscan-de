# Outreach Dossier & Draft Rules

## Candidate Ground Truth (Never Invent Beyond This)

Filled 2026-12-03 from the resume source packet ("claude data resume packet", Google Drive),
the same packet `resumes.py` reads as `RESUME_PACKET`. Every metric below is one the packet
attributes to the candidate's own work. Section references are the packet's.

- Role target: Data Engineer, 2+ YOE (packet §3: tenure 2 years 1 month, Aug 2024 – Sep 2026;
  write "2+ years" and never more). Immediate joiner.
- Engagement preference: Full-time or 2-week fixed-scope paid sprint.
- Core stack (packet §4 SYS-J, §6, §8): Python, SQL, PySpark, Apache Airflow, dbt, Snowflake,
  Kafka (Amazon MSK), Debezium CDC, Apache Iceberg, Delta Lake, Databricks, AWS (S3, EMR, Glue,
  IAM, Lambda, ECS), PostgreSQL, Great Expectations, Docker, GitHub Actions. Also confirmed:
  Java, Go, FastAPI, pgvector, Kubernetes.
- Proof points (use ONLY verified metrics from here):
  1. **CDC lakehouse** (SYS-J): co-built a Debezium + Kafka (Amazon MSK) CDC pipeline from 6
     tenant-sharded PostgreSQL WMS databases into an Apache Iceberg lakehouse on S3. Owned the
     consumer, deduplication and MERGE layer. Inventory-dashboard freshness went from T+1 nightly
     batch to under 10 minutes.
  2. **Reconciliation** (SYS-J): designed and owned a daily inventory reconciliation job (PySpark
     on EMR, orchestrated in Airflow) comparing bin-level WMS stock with cycle counts and client
     ERP/marketplace feeds across ~40M SKU-location rows. Client-raised stock-discrepancy tickets
     fell 30% in two quarters.
  3. **Open source: github.com/m3rcury02/spark-rag** (§8): incremental bronze/silver/gold
     Databricks pipeline that keeps embeddings in sync with the Spark docs. Content-hash change
     detection re-embedded only 2,689 of 16,910 chunks (15.9%) across three release upgrades.
     A write-audit-publish gate (9 chunk checks, 5 vector checks) stops a load before the gold
     table changes, and an incremental upgrade produced the same 6,051-chunk set as a full reload.
  4. **LLM document extraction** (SYS-D): shipped an LLM-based extraction service for inbound
     packing slips and bills of lading, replacing manual WMS data entry for ~12,000
     documents/month at 94% field-level accuracy.
  5. **Data quality and on-call** (SYS-J): dbt tests and Great Expectations checks on 45 critical
     tables with Slack alerting; on-call rotation for 30+ Airflow DAGs; runbooks for the 10 most
     frequent failure modes.
  6. **Retrieval evaluation** (SYS-A, §8 retrieval-gate): heading-aware chunking raised hit@5 from
     0.71 to 0.83 on an 80-question golden set. Open source: github.com/m3rcury02/retrieval-gate,
     a CI gate that fails a pull request when hit@5 drops past a threshold.

### Excluded on purpose (the packet itself restricts these)
- ~55% cost per conversation (SYS-A): packet marks it "directional".
- Redis 50% fewer reads, LedgerFlow latency/HPA figures: local benchmarks or recorded local tests.
- 140+ warehouses, 700+ daily users: platform scale, "context, not personal ownership".
- Metric-bank "up to X%" figures (§7): usable only once a specific workflow is named.

## Hard Constraints
- Never fabricate product behavior, metrics, or engineering challenges not found in inspected sources.
- Label any inferred stack item clearly as `[inferred from ...]`.
- Never write generic flattery ("Congrats on raising", "love what you're building", "game-changing").
- Keep outreach drafts under 95 words, direct, peer-to-peer, and free of buzzwords ("synergy", "passionate", "rockstar", "delve").
- Always leave `[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI]` in the draft.
