import tempfile
import unittest
from pathlib import Path
from main import get_category, organize_directory


class TestLocalWorkflowCLI(unittest.TestCase):
    def test_get_category_known_extensions(self):
        self.assertEqual(get_category(".pdf"), "Documents")
        self.assertEqual(get_category(".PNG"), "Images")
        self.assertEqual(get_category(".zip"), "Archives")
        self.assertEqual(get_category(".py"), "Scripts")

    def test_get_category_unknown_extension(self):
        self.assertEqual(get_category(".unknown"), "Other")
        self.assertEqual(get_category(""), "Other")

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            base = Path(tmp_dir)
            sample = base / "report.pdf"
            sample.write_text("dummy content")

            count = organize_directory(base, dry_run=True)
            self.assertEqual(count, 1)
            self.assertTrue(sample.exists())
            self.assertFalse((base / "Documents").exists())

    def test_organize_directory_moves_files(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            base = Path(tmp_dir)
            sample = base / "photo.jpg"
            sample.write_text("image bytes")

            count = organize_directory(base, dry_run=False)
            self.assertEqual(count, 1)
            self.assertFalse(sample.exists())
            self.assertTrue((base / "Images" / "photo.jpg").exists())


if __name__ == "__main__":
    unittest.main()
