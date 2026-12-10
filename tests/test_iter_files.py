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

    def test_single_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            file = root / "README.md"
            file.touch()

            actual = list(_iter_files(str(file)))

            self.assertCountEqual(actual,[str(file)])
    

if __name__ == "__main__":
    unittest.main()