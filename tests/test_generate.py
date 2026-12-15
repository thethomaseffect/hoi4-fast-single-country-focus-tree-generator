from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from src.generate import _allowed_spans
from src.pdx import rewrite_focus_costs


class AllowedFocusSpansTests(unittest.TestCase):
    def test_includes_top_level_shared_and_joint_focus_blocks(self) -> None:
        source = """
focus_tree = {
    id = USA_main
    country = { factor = 0 modifier = { tag = USA add = 10 } }
    focus = { id = USA_regular cost = 5 }
}
focus_tree = {
    id = CAN_main
    country = { factor = 0 modifier = { tag = CAN add = 10 } }
    focus = { id = CAN_regular cost = 7 }
}
shared_focus = { id = USA_shared cost = 8 }
joint_focus = { id = USA_joint cost = 9 }
"""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "focus.txt"
            path.write_text(source, encoding="utf-8")
            spans = _allowed_spans(path, ["USA_main"])

        rewritten, changed = rewrite_focus_costs(source, 0, spans)

        self.assertEqual(changed, 3)
        self.assertIn("id = USA_regular cost = 0", rewritten)
        self.assertIn("id = USA_shared cost = 0", rewritten)
        self.assertIn("id = USA_joint cost = 0", rewritten)
        self.assertIn("id = CAN_regular cost = 7", rewritten)

    def test_all_tree_mode_still_includes_every_tree_and_shared_focus(self) -> None:
        source = """
focus_tree = { id = A focus = { id = A_one cost = 2 } }
focus_tree = { id = B focus = { id = B_one cost = 3 } }
shared_focus = { id = common_one cost = 4 }
"""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "focus.txt"
            path.write_text(source, encoding="utf-8")
            spans = _allowed_spans(path, [])

        rewritten, changed = rewrite_focus_costs(source, 0, spans)
        self.assertEqual(changed, 3)
        self.assertIn("id = A_one cost = 0", rewritten)
        self.assertIn("id = B_one cost = 0", rewritten)
        self.assertIn("id = common_one cost = 0", rewritten)


if __name__ == "__main__":
    unittest.main()
