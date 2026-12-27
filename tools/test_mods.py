import unittest

import mods

A = "# Walkers\n\n- Contact: ann\n- Plugin IDs: `walkers`, `walkers|ui`\n\n## What it adds\n\n- `add-unit`: Ironclad\n- `add-ui-element`: a panel\n"
B = "- Contact: bob\n- Plugin IDs: `b`\n\n## What it adds\n\n- `add-unit`: Crawler\n"


class Mods(unittest.TestCase):
    def setUp(self):
        self.page = mods.page([("walkers.md", "2026-12-26", A), ("b-mod.md", "2026-12-27", B)],
                              ["add-unit", "add-faction", "add-ui-element"], {"add-unit": "specs/add-unit.md"})

    def test_a_row_for_each_mod(self):
        self.assertIn(f"| [Walkers]({mods.MAIN}registry/walkers.md) | ann | `walkers`, `walkers\\|ui` | 2026-12-26 |", self.page)
        self.assertIn(f"| [b-mod]({mods.MAIN}registry/b-mod.md) | bob | `b` | 2026-12-27 |", self.page)  # no heading: the file name

    def test_mods_stand_under_their_specs_in_the_list_order(self):
        self.assertIn(f"### [add-unit]({mods.MAIN}specs/add-unit.md)\n\n- Walkers: Ironclad\n- b-mod: Crawler\n\n### add-ui-element\n\n- Walkers: a panel\n", self.page)
        self.assertNotIn("add-faction", self.page)


if __name__ == "__main__":
    unittest.main()
