import unittest
from pathlib import Path

from image_processing.preprocessing import (
    load_image,
    convert_to_grayscale,
    binarize
)

from image_processing.table_detection import (
    find_table
)


class TestImageProcessing(unittest.TestCase):

    def setUp(self):

        self.image_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "images"
            / "sheet_01.jpeg"
        )

    def test_image_can_be_loaded(self):

        image = load_image(
            self.image_path
        )

        self.assertIsNotNone(
            image
        )

    def test_grayscale_conversion(self):

        image = load_image(
            self.image_path
        )

        gray = convert_to_grayscale(
            image
        )

        self.assertEqual(
            len(gray.shape),
            2
        )

    def test_binarization(self):

        image = load_image(
            self.image_path
        )

        gray = convert_to_grayscale(
            image
        )

        binary = binarize(
            gray
        )

        self.assertEqual(
            len(binary.shape),
            2
        )

    def test_table_detection(self):

        image = load_image(
            self.image_path
        )

        x, y, width, height = find_table(
            image
        )

        self.assertGreater(
            width,
            500
        )

        self.assertGreater(
            height,
            200
        )


if __name__ == "__main__":
    unittest.main()