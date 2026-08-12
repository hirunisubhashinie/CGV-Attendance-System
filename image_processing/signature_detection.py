import cv2
import numpy as np


def remove_table_lines(binary_image):
    """Remove long horizontal and vertical table lines."""

    horizontal_kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (
            max(10, binary_image.shape[1] // 3),
            1
        )
    )

    vertical_kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (
            1,
            max(10, binary_image.shape[0] // 2)
        )
    )

    horizontal_lines = cv2.morphologyEx(
        binary_image,
        cv2.MORPH_OPEN,
        horizontal_kernel
    )

    vertical_lines = cv2.morphologyEx(
        binary_image,
        cv2.MORPH_OPEN,
        vertical_kernel
    )

    table_lines = cv2.bitwise_or(
        horizontal_lines,
        vertical_lines
    )

    cleaned = cv2.subtract(
        binary_image,
        table_lines
    )

    return cleaned


def calculate_signature_score(cell):
    """Calculate two scores:

    1. Blue-ink ratio
    2. Remaining dark-ink ratio

    These help identify signatures written
    with different coloured pens.
    """

    blue, green, red = cv2.split(cell)

    blue_pixels = (
        (blue.astype(int) - red.astype(int) > 25)
        &
        (blue.astype(int) - green.astype(int) > 10)
        &
        (blue < 240)
    )

    blue_ratio = np.mean(blue_pixels)

    gray = cv2.cvtColor(
        cell,
        cv2.COLOR_BGR2GRAY
    )

    binary = cv2.threshold(
        gray,
        200,
        255,
        cv2.THRESH_BINARY_INV
    )[1]

    cleaned = remove_table_lines(binary)

    dark_ratio = np.mean(cleaned > 0)

    return blue_ratio, dark_ratio


def detect_signatures(table_image):
    """Detect signatures for six students.

    Returns:
        list of dictionaries containing:
        row number
        signature presence
        scores
        cropped signature
    """

    table_height, table_width = table_image.shape[:2]

    # Approximately 15% of the table is the header.
    header_height = int(table_height * 0.15)

    student_area_height = table_height - header_height

    row_height = student_area_height / 6

    results = []

    for row in range(6):

        y1 = int(
            header_height + row * row_height
        ) + 8

        y2 = int(
            header_height + (row + 1) * row_height
        ) - 8

        # Signature column starts around 74%.
        x1 = int(table_width * 0.74) + 8
        x2 = int(table_width * 0.99) - 8

        cell = table_image[
            y1:y2,
            x1:x2
        ]

        blue_ratio, dark_ratio = calculate_signature_score(
            cell
        )

        # Thresholds selected after testing
        # the five provided signing sheets.
        present = (
            blue_ratio >= 0.015
            or dark_ratio >= 0.060
        )

        results.append({
            "row": row + 1,
            "present": bool(present),
            "blue_ratio": float(blue_ratio),
            "dark_ratio": float(dark_ratio),
            "image": cell
        })

    return results
