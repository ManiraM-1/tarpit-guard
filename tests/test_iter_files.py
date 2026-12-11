import tempfile
from pathlib import Path
import unittest

from tarpit_guard.cli import _iter_files

class IterFilesTest(unittest.TestCase):

    def test_supported_extensions(self):
        extensions = [".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".py"]

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            expected = []

            for extension in extensions:
                file = root / f"sample{extension}"
                file.touch()
                expected.append(str(file))

            actual = list(_iter_files(str(root)))

            self.assertCountEqual(actual, expected)
        
    def test_unsupported_extensions(self):
        extensions = [".md" , ".json" , ".txt"]

        with tempfile.TemporaryDirectory() as temp :
            root = Path(temp)

            for extension in extensions:
                file = root / f"sample{extension}"
                file.touch()

            actual = list(_iter_files(str(root)))

            self.assertCountEqual(actual,[])

    def test_skipped_directories(self):
        skip_dirs = [
            "node_modules",
            ".git",
            "dist",
            "build",
            "__pycache__",
            ".venv",
        ]

        with tempfile.TemporaryDirectory() as temp :
            root = Path(temp)

            expected = []

            for directory in skip_dirs:
                folder = root /directory
                folder.mkdir()

                file = folder / "sample.js"
                file.touch()

            nested_folder = root / "src" / "node_modules"
            nested_folder.mkdir(parents=True)

            nested_file = nested_folder/ "x.js"
            nested_file.touch()

            actual = list(_iter_files(str(root)))

            self.assertCountEqual(actual,expected)

    def test_custom_directory_scanned_by_default(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "vendor"
            folder.mkdir()

            file = folder / "sample.js"
            file.touch()

            acutal = list(_iter_files(str(root)))

            self.assertCountEqual(acutal,[str(file)])

    def test_custom_excluded_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            vendor = root / "vendor"
            vendor.mkdir()
            (vendor / "sample.js").touch()

            app_file = root / "app.js"
            app_file.touch()

            actual = list(_iter_files(str(root), ["vendor"]))

            self.assertCountEqual(actual,[str(app_file)])

    def test_multiple_custom_exclusions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            (root / "vendor").mkdir()
            (root / "vendor" / "vendor.js").touch()

            third_party = root / "third_party"
            third_party.mkdir()
            (third_party / "library.js").touch()

            nested_vendor = root / "src" / "vendor"
            nested_vendor.mkdir(parents=True)
            (nested_vendor / "nested.js").touch()

            app_file = root / "app.js"
            app_file.touch()

            actual = list(_iter_files(str(root) , ["vendor", "third_party"]))

            self.assertCountEqual(actual, [str(app_file)])

    def test_single_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            file = root / "README.md"
            file.touch()

            actual = list(_iter_files(str(file)))

            self.assertCountEqual(actual,[str(file)])
    

if __name__ == "__main__":
    unittest.main()