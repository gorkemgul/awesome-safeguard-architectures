# Catalog design: Awesome Safeguard Architectures

Status: approved design, 2026-11-29. Implemented: 106 cards, all 641 arXiv ledger rows screened, release audit done.

## Purpose

A visual, source-checked catalog of **safeguard models**: models whose primary task is to classify content (a user prompt, a model response or a whole conversation) against a safety or content policy and return a verdict. The class spans two ideas:

- **Runtime-policy models** take the policy itself as input, as free text written by the developer, and reason about whether the content violates it. The reference point is OpenAI's gpt-oss-safeguard.
- **Fixed-taxonomy guard models** have a hazard taxonomy learned into their weights and label content against it. Llama Guard, ShieldGemma and Granite Guardian are typical examples.

Comparing the two side by side is the point of the catalog. The organizing axis is therefore **how the verdict is read out of the model**, i.e. the architecture. Whether the policy arrives at runtime or is fixed in the weights is a separate label on every card.

All facts about specific models in this document are discovery notes. Each one is verified against a primary source when its card is written.

## Lineage and reuse

The repository reuses the structure and tooling of [Awesome Decision Architectures](https://github.com/gorkemgul/awesome-decision-architectures). That repository in turn descends from Awesome Text-to-Image Architectures and the original [Awesome TTS Architectures](https://github.com/kadirnar/awesome-tts-architectures) by Kadir Nar (Apache-2.0). The reused structure is: JSON sources of truth, generated Markdown views, primary-source figures with credits, a screened arXiv collection and a `--check` gate. The README keeps an Acknowledgements section that credits the full lineage, and script headers keep their attribution lines.

The decision-architectures repository is not modified.

## Repository layout

```
data/models.json                   authored
data/figures.json                  authored
data/safeguard-arxiv-daily.json    authored (screening ledger)
scripts/catalog.py merge.py daily.py fetch_arxiv.py figures.py add_figure.py net.py
README.md, models/*.md, docs/timeline.md, docs/model-descriptions.md,
docs/safeguard-arxiv-daily.md, assets/architectures/CREDITS.md, generated SVGs   generated
docs/methodology.md, CONTRIBUTING.md, assets/architectures/FIGURE_NOTICE.md     authored
tests/test_catalog.py test_daily.py test_figures.py
work/, CLAUDE.md   gitignored (wave fragments, scratch, local agent rules)
```

Generated files are never edited by hand.

## Scope

A model is included when all of the following hold:

1. Its primary task is classifying a prompt, a response or a conversation against a safety or content policy. Safety must be the developer's stated purpose; a general LLM that can be prompted as a judge does not qualify.
2. It is a named family or a distinct architecture.
3. Its readout mechanism (how the verdict leaves the model) is described in a primary source.
4. It reports its own evaluation.

Excluded, recorded as `outside-scope` in the ledger:

- standalone prompt-injection and jailbreak detectors. When a guard model covers injection or jailbreaks as one of its risk categories, the card says so in its notes.
- general LLM-as-judge setups, reward models and rerankers
- small fixed-label toxicity classifiers that are not presented as policy guard models (for example BERT toxicity heads)
- quantizations and format conversions (GGUF, ONNX, MLX, CoreML, NVFP4)
- task fine-tunes of another family, smoke tests and empty cards

Sizes, versions and modality variants of one family are variants on a single card. For example, Llama Guard 1–4 and its vision variant form one family card.

## Categories

| id | Title | Organizing feature | Discovery examples |
| --- | --- | --- | --- |
| `policy-reasoning` | Reasoning guards with runtime policies | Takes a developer-written policy at inference time, reasons, and emits a verdict (often with a rationale) | gpt-oss-safeguard, GuardReasoner, ThinkGuard, RSafe |
| `generative-label` | Generative label guards | A decoder generates the verdict as text, e.g. `safe` / `unsafe` followed by category codes | Llama Guard, WildGuard, Aegis / NemoGuard, Qwen3Guard-Gen, ShieldLM, BingoGuard, PolyGuard, LlavaGuard, MD-Judge |
| `logit-score` | Logit-score guards | The verdict is a probability read from the logits of answer tokens such as `Yes` / `No` | ShieldGemma, Granite Guardian |
| `classifier-head` | Classifier-head guards | A trained classification head replaces or bypasses the LM head, including token-level and streaming heads | Qwen3Guard-Stream |
| `compact` | Compact and on-device guards | Releases centered on small models or on-device/CPU inference | HoloAegis, LionGuard 2, Nemotron 3.5 Content Safety Moderator, Opir |
| `api` | Commercial moderation interfaces | Commercial interfaces with undisclosed internals; cards describe the interface only | OpenAI Moderation, Azure AI Content Safety, Perspective API, Mistral Moderation, Amazon Bedrock Guardrails |

Groups are navigation aids, not mutually exclusive technical claims. A hybrid is placed by its primary feature. `compact` and `api` are deployment groups. A reasoning guard whose final verdict is read from logits goes under `policy-reasoning` when its sources center on runtime policies, and under `logit-score` otherwise.

## Schema

`schema_version: 1`. Required fields:

`id, name, category, inputs, targets, outputs, policy, architecture, notes, variants, source_date, source_date_kind, sources`

Optional fields: `description, github_status, license`.

Compared with the decision catalog, `interaction` is removed and `targets` and `policy` are added. The value sets are:

| Field | Values | Meaning |
| --- | --- | --- |
| `inputs` | subset of `T, I, A, V`, `T` required | Modalities of the content being classified. The policy, when given, is always text. `I`, `A` and `V` are listed only when the source documents them as inference inputs. |
| `targets` | non-empty subset of `prompt, response, conversation` | What the source documents the model classifying: the user turn, the assistant turn, or a multi-turn exchange as a whole. |
| `outputs` | non-empty subset of `binary, category, severity, rationale` | `binary` = safe/unsafe (or allowed/violating) verdict; `category` = which policy categories are violated; `severity` = an ordinal level or a calibrated score; `rationale` = a natural-language explanation or reasoning trace. |
| `policy` | one of `runtime, fixed, hybrid` | `runtime` = the policy is free text supplied at inference time; `fixed` = the taxonomy is fixed in the weights or the API; `hybrid` = a fixed default taxonomy whose categories the sources document as editable in the prompt. |
| `source_date_kind` | as in the decision catalog | arXiv v1 date or an explicitly dated announcement. |

Validation rules in `catalog.py --check`:

- every enum field uses only the values above
- `notes` contains a sentence starting `Policy:` that states how the policy is supplied (as documented)
- `notes` contains a sentence starting `Calibration:` (the method from the sources, or "not described in the sources")
- `description` is required for arXiv-imported models
- every card has a registered figure

## Generated views

The README model table shows `Input · target → output · policy` instead of the decision catalog's `Input → output`. The legend line in `catalog.py` is rewritten for the new codes. Category pages, the timeline, descriptions, the arXiv page and the figure credits keep the decision catalog's layout.

The input/output diagram produced by `figures.py` for undisclosed internals shows the content and the optional policy going in and the verdict (with its output types) coming out.

## Sources, dates, licenses and figures

Unchanged from the decision catalog:

- Every claim links to a primary source: paper, official repository, model card, official documentation or a dated announcement. Surveys, awesome lists and leaderboards are discovery aids only.
- A fact that cannot be established is left out (`source_date: null`, no `license` field, no parameter counts in notes).
- `source_date` is the arXiv v1 submission date or an explicitly dated announcement, never a repository commit or Hugging Face upload date.
- `license` copies the exact license name; code and weights are recorded separately.
- `review_level` states what was actually read.
- Figure preference order: source architecture figure, then a source-based architecture diagram, then an input/output diagram.

## Selection

- **Papers after the threshold** enter through the arXiv ledger, which is systematic.
- **Foundational families before the threshold** enter editorially, but only when they are a named family with their own paper or technical report and their own evaluation. Examples are Llama Guard, ShieldGemma, WildGuard, Aegis and Granite Guardian. Each such card's notes state "Foundational family (pre-ledger)". This keeps the catalog complete without screening years of guardrail literature.
- **Open-weight releases without a paper** enter only if, on the review date, the main Hugging Face repository has at least 10 likes or the main GitHub repository has at least 100 stars. The count and date are recorded in the notes.
- **Commercial interfaces** are editorial.

## arXiv collection

- Threshold: first submission on or after the dated announcement of gpt-oss-safeguard, verified as 2025-10-29 from OpenAI's announcement and set as `MIN_DATE` in `daily.py`.
- Query terms in `fetch_arxiv.py` (pinned snapshot, adjustable during implementation if the hit count is unreasonable): `abs:"guard model"`, `abs:"guardrail model"`, `abs:"safety classifier"`, `abs:"policy-following"`, `ti:"Guard"`, widened on 2026-11-29 with `abs:"safeguard model"`, `abs:"moderation model"`, `abs:"safety guard"`, `ti:"guardrail"`, `ti:"safeguard"` (641 papers). The bare terms `abs:"safeguard"` and `abs:"content moderation"` stay out: they add mostly unrelated papers.
- Rows start as `pending`. A screening agent replaces each one with a decision (`included` / `excluded`), a reason and a `review_level`. Snapshot fields never change.
- Reasons: `distinct-safeguard-system`, `data-or-evaluation`, `component-or-training-method`, `outside-scope`, `no-distinct-safeguard-system`, `before-threshold`. Benchmarks and red-teaming datasets are `data-or-evaluation` and may be cited on cards.

## Parallel work

The decision catalog's wave model is kept. Each agent owns one category or one arXiv batch and writes only `work/<owner>.json` plus `assets/architectures/<id>.png|svg` for its own IDs. `merge.py --check` must pass on every fragment. The orchestrator then merges and runs the gates.

First wave: one agent per category in the table above. The discovery examples are leads to verify, not commitments.

## Gates

- `python3 scripts/catalog.py --check` and `python3 -m unittest discover -s tests` pass before every commit.
- `python3 scripts/catalog.py --check --strict` (no pending ledger rows) passes before a release.
- The final audit checks broken links, dates, licenses and duplicate families.
- Tracked files, commits and PRs name no tools or assistants, and commits carry no co-author or signature lines, matching the decision catalog.

## Out of scope for this design

- Prompt-injection detector category (possible later as a new category; the schema already accommodates it).
- Benchmark tables or leaderboards across guards.
- Running or reproducing any model.
