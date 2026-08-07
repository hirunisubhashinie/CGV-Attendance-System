import cv2
from pathlib import Path


def load_image(image_path):
    """
    Load an image from the given path.
    """

    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(
            f"Unable to load image: {image_path}"
        )

    return image


def resize_image(image, width=1200):
    """
    Resize image while maintaining aspect ratio.
    """

    height, current_width = image.shape[:2]

    if current_width <= width:
        return image

    scale = width / current_width
    new_height = int(height * scale)

    return cv2.resize(
        image,
        (width, new_height),
        interpolation=cv2.INTER_AREA
    )


def convert_to_grayscale(image):
    """
    Convert BGR image to grayscale.
    """

    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def remove_noise(gray_image):
    """
    Reduce small image noise using Gaussian blur.
    """

    return cv2.GaussianBlur(
        gray_image,
        (5, 5),
        0
    )


def binarize(gray_image):
    """
    Convert grayscale image into a binary image.

    Otsu thresholding automatically selects
    a suitable threshold.
    """

    _, binary = cv2.threshold(
        gray_image,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    return binary


def preprocess(image_path, output_dir=None):
    """
    Execute the complete preprocessing pipeline.

    Returns:
        original
        resized
        grayscale
        blurred
        binary
    """

    original = load_image(image_path)

    resized = resize_image(original)

    grayscale = convert_to_grayscale(resized)

    blurred = remove_noise(grayscale)

    binary = binarize(blurred)

    if output_dir:

        output_dir = Path(output_dir)
        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        cv2.imwrite(
            str(output_dir / "01_original.jpg"),
            resized
        )

        cv2.imwrite(
            str(output_dir / "02_grayscale.jpg"),
            grayscale
        )

        cv2.imwrite(
            str(output_dir / "03_blurred.jpg"),
            blurred
        )

        cv2.imwrite(
            str(output_dir / "04_binary.jpg"),
            binary
        )

    return {
        "original": resized,
        "grayscale": grayscale,
        "blurred": blurred,
        "binary": binary
    }