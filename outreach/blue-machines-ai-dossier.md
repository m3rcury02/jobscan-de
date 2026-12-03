# Blue Machines AI: Outreach Dossier

Researched 2026-12-03 · Target: **AI Data Engineer (Speech & Language)** (1–2 yrs) · Angle: **full-time** · Proof point: **#3 spark-rag (open source)** · Fit: **moderate; real gaps in speech data**

## Company Snapshot

- **What it does, in engineering terms:** enterprise voice and conversational AI agents.
  Product pages list AI Agents, Intuition (customer engagement), Cortex (conversational
  intelligence), Inference Cloud (model serving), AI Systems and Custom Models.
  Source: [bluemachines.ai](https://bluemachines.ai/)
- **What this role does:** owns the training and evaluation data for their in-house
  STT, LLM, TTS, speech-to-speech, language-ID and intent models, built for Indian languages
  and code-mixed speech, and covering pretraining, SFT and RL data.
  Source: [JD](https://apply.workable.com/j/43D54A4FB2)
- **Deployments (from blog post titles only; posts not read):** Aditya Birla Capital
  ("rollout in six weeks"), Star Air (24x7 passenger support), GCAS Gujarat (statewide
  admission support). Source: [blog.bluemachines.ai](https://blog.bluemachines.ai/)
- **Stage:** "Small, early AI team" (JD). Funding and headcount: Unknown from public sources.
  No public GitHub or Hugging Face presence found.

## Verified Stack & Signals

From the JD's requirements, which describe the candidate rather than stating "our stack", so
every row is `[inferred from JD requirements]`. Source: [JD](https://apply.workable.com/j/43D54A4FB2)

| Area | Tools named |
|---|---|
| Data processing | Python, Hugging Face Datasets, pandas/Polars; Ray, Spark or Dask; cloud object storage |
| Audio | librosa, torchaudio, sox, ffmpeg; forced alignment (CTC, Montreal Forced Aligner, VAD chunking) |
| Training targets | NeMo, ESPnet, Hugging Face TRL, Unsloth, Axolotl |
| Data quality | MinHash dedup, model-based quality classifiers, test-set contamination checks |
| Indic text | IndicNLP, IndicTrans2, Aksharamukha, indic-transliteration; IndicVoices, Kathbath, Sangraha |
| Labelling | Label Studio |

Stated requirements worth noting: "versioning and lineage so every run is reproducible";
"dataset cards stating what went in, why, and in what proportion"; "ship a working first version
within days, not weeks".

## Engineering Angle

**Likely near-term bottlenecks (stated in the JD):**
1. Reproducible, versioned dataset builds across six model types.
2. Per-model evaluation pipelines (WER/CER, MOS, F1, LLM-as-judge).
3. Closing the loop: mining production call failures back into training and test data.

**Proof point match:** #3 spark-rag, which is public and checkable. It shows incremental
change detection, idempotent MERGEs, a write-audit-publish quality gate, and a reproducibility
check (an incremental run matched a full reload exactly). That maps to bottleneck 1. #6
retrieval evaluation (golden set from production tickets, hit@5 0.71 → 0.83) maps to
bottlenecks 2–3 and is the follow-up.

**Angle: full-time.** There's a live full-time req with a 1–2 year band and a small, early
team; with an open req, asking for a chat beats proposing a sprint.

## Risk / Unknowns

- **Biggest gap: no speech or audio data work in your packet** (no ASR/TTS manifests,
  alignment, librosa/torchaudio, or SFT/RL dataset building). Your evidence is text and
  embeddings only.
- **"Read or speak at least one Indian language besides English" is a stated requirement.**
  Your packet doesn't record this. Add it yourself if it's true.
- **Thin public info:** no engineering blog posts read, no GitHub/HF found; the Workable API
  call failed (non-JSON), so I read the posting page instead.
- Hiring manager: Unknown from public sources.

## Outreach Draft

```
[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI] That made me read your AI Data Engineer (Speech & Language) post closely, especially reproducible runs.
I built github.com/m3rcury02/spark-rag, an incremental Databricks pipeline whose content-hash change detection re-embedded only 2,689 of 16,910 chunks across three release upgrades.
A write-audit-publish gate (9 chunk, 5 vector checks) blocks bad loads, and an incremental upgrade reproduced the full reload's 6,051 chunks exactly.
Open to a 15-minute chat on how that carries over to speech and text training data?
```

_Draft audit (2026-12-03, `outreach/audit_drafts.py` plus a manual read): 4 lines; 85 words, 75 without the placeholder, leaving ~19 words for your observation; every figure traces to CLAUDE.md proof point #3; no banned phrases._
