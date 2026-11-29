from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import figures  # noqa: E402

MODEL = {"name": "Demo", "architecture": "Reasoning decoder that reads a runtime policy", "policy": "runtime",
         "inputs": ["T", "I"], "targets": ["prompt", "response"], "outputs": ["binary", "category", "severity", "rationale"]}


class FiguresTest(unittest.TestCase):
    def test_interface_labels(self):
        svg = figures.render_interface(MODEL)
        for text in ("Text content", "Image content", "binary · safe/unsafe", "category · labels", "severity · level",
                     "rationale · text", "CONTENT INPUTS", "VERDICT OUTPUTS", "policy: runtime · prompt, response"):
            self.assertIn(text, svg)
        self.assertNotIn("interaction", svg)

    def test_policy_node_kind(self):
        diagram = {"evidence": "Model card, Usage", "width": 800, "height": 400,
                   "nodes": [{"id": "a", "label": "Content", "x": 20, "y": 120, "w": 150, "h": 60, "kind": "input"},
                             {"id": "p", "label": "Policy text", "x": 20, "y": 260, "w": 150, "h": 60, "kind": "policy"},
                             {"id": "b", "label": "Reasoning decoder", "x": 300, "y": 120, "w": 150, "h": 60, "kind": "model"},
                             {"id": "c", "label": "Verdict", "x": 560, "y": 120, "w": 150, "h": 60, "kind": "output"}],
                   "edges": [{"from": "a", "to": "b"}, {"from": "p", "to": "b"}, {"from": "b", "to": "c"}]}
        figures.validate_architecture(diagram)
        self.assertIn("Policy text", figures.render_architecture(MODEL, diagram))


if __name__ == "__main__":
    unittest.main()
