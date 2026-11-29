from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import figures  # noqa: E402

MODEL = {"name": "Demo", "architecture": "Encoder with a per-option mask readout", "interaction": "systemone",
         "inputs": ["T", "I"], "outputs": ["noul", "choice", "score"]}


class FiguresTest(unittest.TestCase):
    def test_interface_labels(self):
        svg = figures.render_interface(MODEL)
        for text in ("Text / JSON state", "Image state", "noul · P(yes)", "choice · P(option)", "score · level probabilities", "STATE INPUTS", "QUESTION TYPES"):
            self.assertIn(text, svg)

    def test_decision_node_kinds(self):
        diagram = {"evidence": "config.json", "width": 800, "height": 400,
                   "nodes": [{"id": "a", "label": "State", "x": 20, "y": 120, "w": 150, "h": 60, "kind": "input"},
                             {"id": "b", "label": "Slot head", "x": 300, "y": 120, "w": 150, "h": 60, "kind": "head"},
                             {"id": "c", "label": "Temperature", "x": 560, "y": 120, "w": 150, "h": 60, "kind": "calibration"}],
                   "edges": [{"from": "a", "to": "b"}, {"from": "b", "to": "c"}]}
        figures.validate_architecture(diagram)
        self.assertIn("Slot head", figures.render_architecture(MODEL, diagram))


if __name__ == "__main__":
    unittest.main()
