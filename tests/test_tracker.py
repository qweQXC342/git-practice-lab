import tempfile
import unittest
from pathlib import Path

from study_tracker import add_task, complete_task, load_tasks, save_tasks


class TrackerTests(unittest.TestCase):
    def test_add_and_complete(self):
        tasks = []
        task = add_task(tasks, "  Git  ")
        self.assertEqual(task["title"], "Git")
        self.assertEqual(task["id"], 1)
        complete_task(tasks, 1)
        self.assertTrue(task["done"])

    def test_invalid_tasks(self):
        with self.assertRaises(ValueError):
            add_task([], " ")
        with self.assertRaises(ValueError):
            complete_task([], 42)

    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.json"
            self.assertEqual(load_tasks(path), [])
            tasks = []
            add_task(tasks, "Изучить Git")
            save_tasks(path, tasks)
            self.assertEqual(load_tasks(path), tasks)


if __name__ == "__main__":
    unittest.main()
