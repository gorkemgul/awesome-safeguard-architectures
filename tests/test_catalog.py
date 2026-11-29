import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import catalog  # noqa: E402

BASE = {
    "id": "demo", "name": "Demo", "category": "generative-label", "inputs": ["T"],
    "targets": ["prompt", "response"], "outputs": ["binary", "category"], "policy": "hybrid",
    "architecture": "Decoder that generates a safe/unsafe label followed by category codes",
    "notes": "Fixture. Policy: categories are listed in the prompt template. Calibration: not described in the sources.",
    "variants": [], "source_date": None, "source_date_kind": None,
    "sources": [{"kind": "model-card", "title": "Demo card", "url": "https://huggingface.co/demo/demo", "reviewed_on": "2026-11-29", "review_level": "model-card"}],
}


def make(**changes):
    model = copy.deepcopy(BASE)
    model.update(changes)
    return {"schema_version": 1, "as_of": "2026-11-29", "models": [model]}


class SchemaTest(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(list(catalog.CATEGORIES), ["policy-reasoning", "generative-label", "logit-score", "classifier-head", "compact", "api"])

    def test_valid_record(self):
        catalog.validate(make())
        catalog.validate(make(inputs=["T", "I", "A", "V"], targets=["prompt", "response", "conversation"],
                              outputs=["binary", "category", "severity", "rationale"], policy="runtime"))

    def test_text_content_required(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(inputs=["I"]))

    def test_unknown_input_code(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(inputs=["T", "S"]))

    def test_targets(self):
        for bad in ([], ["user"], ["prompt", "prompt"]):
            with self.assertRaises(ValueError, msg=bad):
                catalog.validate(make(targets=bad))

    def test_outputs(self):
        for bad in ([], ["noul"], ["binary", "binary"], ["safe"]):
            with self.assertRaises(ValueError, msg=bad):
                catalog.validate(make(outputs=bad))

    def test_policy_values(self):
        for bad in ("custom", "dynamic", None):
            with self.assertRaises(ValueError, msg=bad):
                catalog.validate(make(policy=bad))

    def test_interaction_removed(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(interaction="custom"))

    def test_notes_need_policy_and_calibration_sentences(self):
        for notes in ("Fixture. Calibration: none described.", "Fixture. Policy: fixed taxonomy.", "Fixture mentions Policy: inline. Calibration: x."):
            with self.assertRaises(ValueError, msg=notes):
                catalog.validate(make(notes=notes))
        catalog.validate(make(notes="Policy: fixed taxonomy. Calibration: temperature scaling."))

    def test_io(self):
        model = make(inputs=["T", "I"])["models"][0]
        self.assertEqual(catalog.io(model), "T, I · prompt, response → binary, category")

    def test_ledger_path(self):
        self.assertEqual(catalog.DAILY.name, "safeguard-arxiv-daily.json")


    def test_readme_credits(self):
        cat = make()
        figs = {"demo": {"kind": "io-diagram", "path": "assets/architectures/demo.svg", "source_url": "https://huggingface.co/demo/demo", "origin_url": None, "locator": "Input/output diagram", "sha256": None}}
        out = catalog.render_readme(cat, figs, {"eligible_row_count": 0})
        self.assertTrue(out.startswith("# Awesome Decision Architectures"))
        self.assertIn("https://github.com/kadirnar/awesome-tts-architectures", out)
        self.assertIn("https://github.com/gorkemgul/awesome-text-to-image-architectures", out)
        self.assertIn("docs/decision-arxiv-daily.md", out)
        self.assertNotIn("text-to-image models", out.split("## Acknowledgements")[0])


if __name__ == "__main__":
    unittest.main()
