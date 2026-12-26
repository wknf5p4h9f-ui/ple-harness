# kelly-ple-harness-neon

An agent harness for Physical-Engineering's Last Exam (PLE), paired with Gemini 4 Neon (`google-cloud/gemini-4-neon`). Built from the competition kit's Chat Completions reference loop.

## What it adds to the reference loop

- **Engineer workflow prompt.** Read the whole record first, write the facts the work depends on (with their source) to a file, then build, check and report.
- **Checking tools inside the task container.**
  - Register check: every required output table exists and has the rows the brief asks for.
  - Clash check: IFC geometry against the modelled building, reporting hard clashes.
  - MEP router: grid A* routing of services with the required clearances.
- **Finish gate.** When the agent says it is done, the relevant checks run; a failure goes back to the agent as a message instead of ending the task.
- **Task-specific notes.** The MEP router note and the clash gate are switched on by words in the brief (route, clash, IFC, drawings).

## Files

| File | Purpose |
|---|---|
| `serve.py` | Agent loop, tools, finish gate, context compaction, deadline handling |
| `taskbridge.py` | Serve protocol implementation (from the kit) |
| `requirements.txt` | Pinned dependencies |
| `submission.yaml` | Model declaration, install and serve commands |
| `artifacts/` | One dev run per task, produced by this harness |
| `LICENSE` | Apache-2.0 |

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `MODEL_BASE_URL`, `MODEL_API_KEY` | set by the platform | OpenAI-compatible Chat Completions endpoint |
| `REASONING_EFFORT` | `high` | Dropped automatically if the endpoint rejects it |
| `TOKEN_BUDGET` | `10000000` | Token cap per task |
| `COMPACT_AT_TOKENS` | `300000` | Context size that triggers compaction |

## Model note

The dev artifacts were generated with Gemini 4 Neon through Google AI Studio (`gemini/gemini-4-neon`). `submission.yaml` declares `google-cloud/gemini-4-neon`, the same model on Vertex AI; `serve.py` is unchanged between the two.

## Reproduce

```
kit check
kit artifacts
```
