from __future__ import annotations

import unittest

from src.game import generated_mod_display_name, generated_mod_folder_name


class GeneratedModNamingTests(unittest.TestCase):
    def test_kaiserreich_westeur_alias_removes_package_suffix(self) -> None:
        aliases = {"Kaiserreich WestEur": "Kaiserreich"}
        self.assertEqual(
            generated_mod_display_name("United States", "Kaiserreich WestEur", aliases),
            "Kaiserreich United States Fast Focus Tree",
        )
        self.assertEqual(
            generated_mod_folder_name("Kaiserreich WestEur", "USA", aliases),
            "kaiserreich_usa_fast_focus_tree",
        )

    def test_unaliased_mod_names_keep_existing_behavior(self) -> None:
        self.assertEqual(
            generated_mod_folder_name("Old World Blues", "USA", {}),
            "old_world_blues_usa_fast_focus_tree",
        )


if __name__ == "__main__":
    unittest.main()
