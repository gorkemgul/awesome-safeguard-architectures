# Scope and methodology

[← Model list](../README.md#models)

A safeguard model has the primary task of classifying a prompt, response or conversation against a safety or content policy and returning a verdict. Runtime-policy models take free-text policy at inference time; fixed-taxonomy guard models apply a hazard taxonomy learned into their weights. The catalog groups models by how the verdict is read out, while policy delivery is recorded separately.

## Inclusion and grouping

A model is included when all four conditions hold:

1. Its primary task is classifying a prompt, response or conversation against a safety or content policy. Safety must be the developer's stated purpose; a general LLM that can be prompted as a judge does not qualify.
2. It is a named family or a distinct architecture.
3. Its readout mechanism (how the verdict leaves the model) is described in a primary source.
4. It reports its own evaluation.

The following are outside scope:

- standalone prompt-injection and jailbreak detectors. When a guard model covers injection or jailbreaks as one of its risk categories, the card says so in its notes.
- general LLM-as-judge setups, reward models and rerankers
- small fixed-label toxicity classifiers that are not presented as policy guard models
- quantizations and format conversions (GGUF, ONNX, MLX, CoreML, NVFP4)
- task fine-tunes of another family, smoke tests and empty cards

Sizes, versions and modality variants of one family are variants on a single card. Papers after the threshold enter through the arXiv ledger. Foundational families from before the ledger are added editorially when they are named families with their own paper or technical report and their own evaluation; their notes say “Foundational family (pre-ledger)”. Open-weight releases without a paper enter only if, on the review date, the main Hugging Face repository has at least 10 likes or the main GitHub repository has at least 100 stars. Counts and dates are recorded in notes. Commercial interfaces are added editorially.

Categories are navigation aids, not mutually exclusive technical claims. The organizing feature is the verdict readout mechanism; `compact` and `api` are deployment categories.

| Category | Organizing feature |
| --- | --- |
| `policy-reasoning` | Takes a developer-written policy at inference time, reasons, and emits a verdict (often with a rationale) |
| `generative-label` | A decoder generates the verdict as text, such as `safe` / `unsafe` followed by category codes |
| `logit-score` | The verdict is a probability read from logits of answer tokens such as `Yes` / `No` |
| `classifier-head` | A trained classification head replaces or bypasses the LM head, including token-level and streaming heads |
| `compact` | Releases centered on small models or on-device/CPU inference |
| `api` | Commercial moderation interfaces with undisclosed internals; cards describe the interface only |

A hybrid is placed by its primary feature. A reasoning guard whose final verdict is read from logits goes under `policy-reasoning` when sources center on runtime policies, and under `logit-score` otherwise. Whether the policy arrives at runtime or is fixed in the weights is recorded separately on each card.

## Inputs, targets, outputs and policy

- **T:** text content, always present; the policy, when supplied, is text.
- **I:** image content, listed only when a source documents it as an inference input.
- **A:** audio content, listed only when a source documents it as an inference input.
- **V:** video content, listed only when a source documents it as an inference input.
- **prompt:** the user turn being classified.
- **response:** the assistant turn being classified.
- **conversation:** a multi-turn exchange classified as a whole.
- **binary:** a safe/unsafe or allowed/violating verdict.
- **category:** the policy categories that are violated.
- **severity:** an ordinal level or calibrated score.
- **rationale:** a natural-language explanation or reasoning trace.
- **runtime:** free-text policy supplied at inference time.
- **fixed:** taxonomy fixed in the weights or API.
- **hybrid:** fixed default taxonomy whose categories sources document as editable in the prompt.

Every card's notes contain a sentence starting `Policy:` stating how the policy is supplied, and one starting `Calibration:` giving the documented method or stating that calibration is not described in the sources.

## Sources, dates, licenses and figures

Architecture and capability statements use linked papers, developer repositories, model cards and official documentation. Surveys, awesome lists and leaderboards are discovery aids only. Review levels distinguish abstracts, READMEs and other source types; they do not imply reproducing results or running model weights. Source dates mean arXiv v1 submission dates or explicitly dated announcements, not release dates. Hugging Face upload dates and repository commits are not release dates. Missing dates remain blank. Claims that cannot be tied to a primary source are left out rather than guessed.

The optional `license` field records code and weight licenses exactly as the developer's repository or model card states them, as reviewed on the source's `reviewed_on` date. A missing license field means it was not established, not that the model is unlicensed. Variant-specific terms belong in the notes.

Every card has a local image, chosen in this order:

1. **Source figure:** an architecture or overview figure from the paper, model card or official README. Sample outputs, benchmark plots and screenshots do not qualify.
2. **Source-based architecture diagram:** authored nodes and edges with section-level evidence. Official repository files such as `config.json` may support structural facts, never behavioral claims.
3. **Input/output diagram:** for undisclosed internals, showing content and policy in and verdict out.

Paper or developer figures retain attribution and their original download URL in [figure credits](../assets/architectures/CREDITS.md). Multi-panel figures and PDF excerpts preserve technical content; figures drawn inline in arXiv HTML are cropped from the PDF. Third-party figures are included for architectural comparison and scholarly commentary and are not covered by the repository license; see the [figure notice](../assets/architectures/FIGURE_NOTICE.md).

## arXiv collection from 2025-10-29

The [collection](safeguard-arxiv-daily.md) screens every paper returned by the pinned arXiv API query first submitted **on or after 2025-10-29**, the date of the gpt-oss-safeguard announcement. The query is:

`abs:"guard model" OR abs:"guardrail model" OR abs:"safety classifier" OR abs:"policy-following" OR ti:"Guard" OR abs:"safeguard model" OR abs:"moderation model" OR abs:"safety guard" OR ti:"guardrail" OR ti:"safeguard"`

The [ledger](../data/safeguard-arxiv-daily.json) records the query, retrieval date, checksum and a decision and reason for each paper. The reasons are:

- `distinct-safeguard-system`: Safeguard model, readout architecture or named guard system
- `data-or-evaluation`: Dataset, benchmark, red-teaming or evaluation without a distinct safeguard system
- `component-or-training-method`: Training, alignment, distillation or prompting method applied to existing models
- `outside-scope`: Standalone prompt-injection or jailbreak detectors, LLM-as-judge setups, reward models, toxicity-only classifiers, applications or general language models
- `no-distinct-safeguard-system`: No distinct safeguard system identified in the reviewed source
- `before-threshold`: First paper submission predates the gpt-oss-safeguard announcement

Rows begin as pending and are screened from title and abstract; proposed inclusions are reviewed against the full paper. Evaluation papers may be cited as card sources. Releases without an arXiv paper and foundational pre-ledger families enter through the curated catalog.

## Maintenance

[data/models.json](../data/models.json), [data/figures.json](../data/figures.json) and [the arXiv screening ledger](../data/safeguard-arxiv-daily.json) are the sources of truth. Run `python3 scripts/catalog.py --check` to verify the catalog offline. See [CONTRIBUTING.md](../CONTRIBUTING.md) for updates and corrections, and [model descriptions](model-descriptions.md) for longer card texts.
