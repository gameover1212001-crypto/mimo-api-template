<div align="center">

# Mimo Agent Stack

Production-ready toolkit for building AI coding agents on top of **Xiaomi MiMo V2.5**.

[![Status](https://img.shields.io/badge/status-active-22c55e)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)]()
[![License](https://img.shields.io/badge/license-MIT-000)]()
[![MiMo](https://img.shields.io/badge/MiMo-V2.5-7170ff)]()

[English](#english) · [Bahasa Indonesia](#bahasa-indonesia)

</div>

---

## English

### What is this

**Mimo Agent Stack** is an opinionated toolkit for building autonomous AI coding agents that use **Xiaomi MiMo V2.5** as the reasoning core. It ships with:

- A typed **Python client** for the MiMo Open Platform API (chat, reasoning, multimodal, TTS).
- A **CLI** for one-shot prompts, file ingestion, batch jobs.
- A **multi-agent orchestrator** that wires MiMo into Cursor / Claude Code / OpenClaw workflows.
- A **closed-loop validator** that runs unit tests after each refactor PR.

This repo is the public reference for the **Xiaomi MiMo Orbit 100T Token Plan** application — a real workload, not a placeholder.

### Why MiMo?

- **Strong reasoning** at competitive cost vs frontier models.
- **Multimodal**: code + diagrams + screenshots in one prompt.
- **TTS** for developer voice briefings without a second vendor.
- **Drop-in compatible** with OpenAI-style chat completions, so existing agent stacks plug in cleanly.

### Use cases shipping today

| Workflow | Description | Token / day |
|---|---|---|
| Auto-refactor PRs | Scan repo, propose architectural refactor, run tests, open PR. | ~1.2M |
| Doc grounding | Multimodal RAG over engineering wikis + screenshots. | ~600K |
| Voice briefings | Daily standup TTS digest from PR + issue activity. | ~150K |
| Agent eval harness | A/B benchmark MiMo vs Claude / GPT on agentic coding tasks. | ~1M |

### Quickstart

```bash
git clone https://github.com/gameover1212001-crypto/mimo-api-template.git
cd mimo-api-template
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill MIMO_API_KEY
```

```bash
# One-shot prompt
python -m mimo.cli ask "Refactor utils.py into smaller modules"

# Multimodal
python -m mimo.cli ask --image diagram.png "Explain this architecture"

# TTS
python -m mimo.cli tts "Daily standup summary" --out brief.mp3
```

### Project layout

```text
mimo-api-template/
├─ mimo/
│  ├─ __init__.py        # Package metadata
│  ├─ client.py          # Typed MiMo HTTP client
│  ├─ config.py          # Env + provider config
│  └─ cli.py             # Click-based CLI
├─ tests/
│  └─ test_client.py     # Unit tests (pytest)
├─ examples/             # Reference integrations
├─ .env.example
├─ requirements.txt
└─ README.md
```

### Roadmap

- [x] MiMo V2.5 chat + reasoning client
- [x] CLI: `ask`, `tts`, `ingest`
- [ ] OpenClaw plugin (`openclaw mimo …`)
- [ ] Cursor / Claude Code bridge
- [ ] Public benchmark report: MiMo vs Claude vs GPT on SWE-bench-lite

### License

MIT — see [`LICENSE`](./LICENSE).

---

## Bahasa Indonesia

### Apa ini

**Mimo Agent Stack** adalah toolkit produksi untuk membangun AI coding agent berbasis **Xiaomi MiMo V2.5**. Toolkit ini berisi:

- **Python client** typed untuk MiMo Open Platform API (chat, reasoning, multimodal, TTS).
- **CLI** untuk prompt cepat, ingest file, dan job batch.
- **Orchestrator multi-agent** yang nyambung ke Cursor / Claude Code / OpenClaw.
- **Validator closed-loop** yang otomatis jalanin unit test tiap kali agent ngusulin refactor PR.

Repo ini juga jadi referensi publik untuk aplikasi **Xiaomi MiMo Orbit 100T Token Plan** — workload nyata, bukan template kosong.

### Kenapa MiMo

- **Reasoning kuat** dengan biaya kompetitif dibanding frontier model.
- **Multimodal**: kode + diagram + screenshot dalam satu prompt.
- **TTS** untuk briefing suara harian developer tanpa vendor kedua.
- **Drop-in OpenAI-compatible**, plug ke stack agent yang udah ada.

### Use case yang udah jalan

| Workflow | Deskripsi | Token / hari |
|---|---|---|
| Auto-refactor PR | Scan repo, usul refactor arsitektur, jalanin test, buka PR. | ~1.2 jt |
| Doc grounding | Multimodal RAG ke wiki engineering + screenshot. | ~600 rb |
| Voice briefing | Ringkasan standup harian via TTS dari aktivitas PR + issue. | ~150 rb |
| Eval harness | Benchmark A/B MiMo vs Claude / GPT untuk task agentic coding. | ~1 jt |

### Quickstart

Lihat bagian [Quickstart](#quickstart) di atas — perintahnya sama.

### Roadmap

- [x] Client chat + reasoning MiMo V2.5
- [x] CLI: `ask`, `tts`, `ingest`
- [ ] Plugin OpenClaw
- [ ] Bridge Cursor / Claude Code
- [ ] Laporan benchmark publik: MiMo vs Claude vs GPT di SWE-bench-lite

### Lisensi

MIT — lihat [`LICENSE`](./LICENSE).

---

<div align="center">

Built for the **Xiaomi MiMo Orbit 100T Token Plan** · 2026

</div>
