import tempfile
import unittest
from pathlib import Path

from study_tracker import add_task, complete_task, filter_tasks, load_tasks, save_tasks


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

    def test_filter_by_status(self):
        tasks = []
        add_task(tasks, "Git")
        add_task(tasks, "CI")
        complete_task(tasks, 2)
        self.assertEqual(len(filter_tasks(tasks, "all")), 2)
        self.assertEqual([task["id"] for task in filter_tasks(tasks, "open")], [1])
        self.assertEqual([task["id"] for task in filter_tasks(tasks, "done")], [2])
        with self.assertRaises(ValueError):
            filter_tasks(tasks, "unknown")


if __name__ == "__main__":
    unittest.main()
