# Contributing

Add a named safeguard model or a distinct architecture release with a paper, official repository, model card or developer documentation. Keep checkpoint sizes and quantizations under the same family unless the architecture changes substantially. See the [methodology](docs/methodology.md) for what is in scope.

1. Edit [data/models.json](data/models.json). Use a stable ID, one short architecture sentence naming the readout mechanism and backbone, concise notes, including a sentence starting `Policy:` and one starting `Calibration:`, and primary-source metadata. Add a `description` for recent models: one short paragraph explaining the readout, how the policy is supplied, what is classified and intended use. Add `license` only when the repository or model card states it. Keep version-specific claims tied to primary sources. Follow an existing record for the complete schema.
2. Add a matching record to [data/figures.json](data/figures.json). Prefer the architecture figure from the primary source, not a benchmark plot. `python3 scripts/add_figure.py list <arxiv-id>` lists a paper's figures with their image URLs; `python3 scripts/add_figure.py fetch <id> --origin-url ... --source-url ... --locator "Figure N"` downloads it, converts it to PNG and prints the record with its SHA-256 checksum. For assembled panels or PDF crops, prepare the PNG yourself, pass it with `--file` and repeat `--origin-url` for every panel. Without a suitable figure, use a source-based architecture diagram, or `add_figure.py io` for a labeled input/output diagram when internals are undisclosed.
3. Regenerate and validate with Python 3.10 or newer:

   ```bash
   python3 scripts/catalog.py
   python3 scripts/catalog.py --check
   python3 -m unittest discover -s tests
   ```

The generator uses only the Python standard library. It checks metadata, duplicate entries, dates, licenses, asset checksums, the arXiv snapshot checksum, local links, anchors and generated-file consistency. Inspect new figures and rendered Markdown before sharing changes.

The optional `description` field appears on the README model card, the category architecture card and in [model descriptions](docs/model-descriptions.md). README cards use the architecture sentence when no separate description is provided.

The [arXiv collection](docs/safeguard-arxiv-daily.md) requires a `description` and `github_status` (`author-linked` or `not-found`) for every included family. Keep the [screening ledger](data/safeguard-arxiv-daily.json) in sync when correcting an imported record. `python3 scripts/fetch_arxiv.py` refreshes the snapshot: new papers arrive as `pending` rows and existing screening labels are kept. New imports require a first arXiv submission on or after 2025-10-29 (the gpt-oss-safeguard announcement); foundational families from before that date are added editorially. `python3 scripts/catalog.py --check --strict` fails while any row is pending.

Do not infer architecture from a product name or API behavior, or list a fixed-label classifier, reranker or LLM-as-judge setup as a safeguard model. Undated sources can remain undated. Repository timestamps and Hugging Face upload dates are not release dates.

Submit corrections with the model ID and supporting source; attribution or removal requests should identify the affected asset. See the [figure notice](assets/architectures/FIGURE_NOTICE.md).
