# PLE Agent Harness v4 — Guarded Execution & Verification

Solo entry for **Google - Agent Harness on Physical-Engineering's Last Exam (PLE)**.

- **Kaggle Writeup:** https://www.kaggle.com/competitions/physical-engineerings-last-exam/writeups/new-writeup-1798129368589
- **Stage 2 Target Model:** `google-cloud/gemini-3.8-flash` (`MAX_OUTPUT_TOKENS: 32000`, `COMPACT_AT_TOKENS: 150000`, `REASONING_EFFORT: high`)
- **License:** Apache-2.0

[figures/fig1_architecture.png]

## Architecture Guardrails (`serve.py`)

Four sequential, model-agnostic guardrails operate on OpenAI-compatible message/tool-call transcripts and workspace side effects with zero extra LLM judge calls inside the harness:

1. **Reasoning Circuit Breaker (`v1`):** Detects repeated empty thinking overflows and pivots budget immediately (`53%` traffic reduction on `data-hall-mep-routing`: `3.08 MB → 1.45 MB`).
2. **Zero-Tool-Call Gate (`v2`):** Blocks premature chat-only code finishes with zero tool invocations, enforcing real execution inside the container.
3. **File-Write Gate (`writes_done > 0`):** Tracks real file-writing operations so exploratory reads alone (`ls -l`) cannot satisfy completion.
4. **Verify-Before-Finish Gate (`v3 → v4`):** Intercepts the first finish attempt and prompts bash verification checks on produced workspace files.

## Controlled Ablations (`data-hall-mep-routing`, `qwen3:4b`, GTX 1660)

| Variant | Run ID | Steps | Exec | Writes | Bytes Down | Time | Artifact | Score |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `v0-baseline` | `20261225-000125` | 0 | 0 | 0 | 3.08 MB | 259 s | `REFUSED` | 0.000 |
| `v1-circuit-breaker` | `20261225-001115` | 2 | 0 | 1 | 1.45 MB | 133 s | `REFUSED` | 0.000 |
| `v2-zero-tool-gate` | `20261225-001639` | 4 | 1 | 3 | 2.02 MB | 209 s | `OK (1 file)` | 0.000 |
| `v3-verify-gate` | `20261225-002928` | 3 | 1 | 2 | 3.09 MB | 265 s | `REFUSED` | 0.000 |
| `v4-mep` | `20261226-164221` | 5 | 2 | 3 | 4.02 MB | 404 s | `OK (1 file)` | 0.000 |

## Cross-Discipline `v4` Evaluation (`qwen3:4b`, 1 deterministic task per discipline)

| Discipline | Task | Steps | Exec | Writes | Bytes Down | Time | Artifact | Workspace |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Mechanical | `data-hall-mep-routing` | 5 | 2 | 3 | 4.02 MB | 404 s | `OK (1 file)` | Usable deliverable |
| Structural | `wind-diaphragm-shear` | 3 | 0 | 0 | 4.06 MB | 443 s | `empty` | 65 files (3.87 MB) |
| Electrical | `mv-conveyance-study` | 6 | 3 | 1 | 7.31 MB | 716 s | `empty` | 89 files (26.6 MB) |
| Civil | `frame-extension-method` | 5 | 2 | 1 | 4.90 MB | 439 s | `empty` | 55 files (23.4 MB) |

`uv run python -m kit artifacts ~/my-harness` passes packaging checks (`1 of 29 dev tasks usable`; 3 empty; 25 missing due to XetHub download timeouts).

## Repository Layout

- `submission.yaml` — Stage 2 configuration (`google-cloud/gemini-3.8-flash`)
- `serve.py` — Guarded harness control loop (v4)
- `taskbridge.py` — Container bridge from `google-research/ple`
- `requirements.txt` — Minimal runtime dependencies
- `artifacts/` — Packed dev evaluation artifacts and trajectories
- `figures/` — Architecture diagram, ablation cost plot, and failure breakdown
- `LICENSE` — Apache-2.0
