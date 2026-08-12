import cv2


def find_table(image):
    """
    Detect the main signing-sheet table.

    Returns:
        x, y, width, height
    """

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    blurred = cv2.GaussianBlur(
        gray,
        (5, 5),
        0
    )

    binary = cv2.threshold(
        blurred,
        180,
        255,
        cv2.THRESH_BINARY_INV
    )[1]

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_LIST,
        cv2.CHAIN_APPROX_SIMPLE
    )

    image_height, image_width = gray.shape

    candidates = []

    for contour in contours:

        x, y, width, height = cv2.boundingRect(contour)

        if height == 0:
            continue

        aspect_ratio = width / height

        if (
            width > image_width * 0.5
            and height > 200
            and image_height * 0.20 < y < image_height * 0.75
            and 1.8 < aspect_ratio < 4.5
        ):
            candidates.append(
                (width * height, x, y, width, height)
            )

    if not candidates:
        raise ValueError(
            "Signing table could not be detected."
        )

    _, x, y, width, height = max(
        candidates,
        key=lambda item: item[0]
    )

    return x, y, width, height


def crop_table(image):
    """
    Crop the detected signing table.
    """

    x, y, width, height = find_table(image)

    return image[
        y:y + height,
        x:x + width
    ]
