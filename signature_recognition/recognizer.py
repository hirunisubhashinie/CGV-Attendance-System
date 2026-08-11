import cv2
import numpy as np


def load_signature(path):
    """
    Load a signature image as a grayscale image.
    """
    image = cv2.imread(
        str(path),
        cv2.IMREAD_GRAYSCALE
    )

    if image is None:
        raise FileNotFoundError(
            f"Unable to load signature: {path}"
        )

    return image


def preprocess_signature(image):
    """
    Resize, blur and binarize a signature image.
    """

    image = cv2.resize(
        image,
        (300, 100)
    )

    image = cv2.GaussianBlur(
        image,
        (3, 3),
        0
    )

    _, binary = cv2.threshold(
        image,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    return binary


def orb_similarity(reference, query):
    """
    Calculate similarity using ORB feature matching.
    """

    orb = cv2.ORB_create(
        nfeatures=1000
    )

    keypoints1, descriptors1 = orb.detectAndCompute(
        reference,
        None
    )

    keypoints2, descriptors2 = orb.detectAndCompute(
        query,
        None
    )

    if descriptors1 is None or descriptors2 is None:
        return 0.0

    matcher = cv2.BFMatcher(
        cv2.NORM_HAMMING,
        crossCheck=True
    )

    matches = matcher.match(
        descriptors1,
        descriptors2
    )

    if not matches:
        return 0.0

    matches = sorted(
        matches,
        key=lambda match: match.distance
    )

    good_matches = [
        match
        for match in matches
        if match.distance < 70
    ]

    score = (
        len(good_matches)
        / max(len(matches), 1)
    )

    return float(score)


def shape_similarity(reference, query):
    """
    Calculate similarity based on signature shape.
    """

    contours1, _ = cv2.findContours(
        reference,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contours2, _ = cv2.findContours(
        query,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours1 or not contours2:
        return 0.0

    contour1 = max(
        contours1,
        key=cv2.contourArea
    )

    contour2 = max(
        contours2,
        key=cv2.contourArea
    )

    distance = cv2.matchShapes(
        contour1,
        contour2,
        cv2.CONTOURS_MATCH_I1,
        0.0
    )

    return float(
        1 / (1 + distance)
    )


def compare_signatures(
    reference_path,
    query_path
):
    """
    Compare a reference signature with a query signature.

    Returns:
        ORB score
        Shape score
        Combined score
    """

    reference = load_signature(
        reference_path
    )

    query = load_signature(
        query_path
    )

    reference = preprocess_signature(
        reference
    )

    query = preprocess_signature(
        query
    )

    orb_score = orb_similarity(
        reference,
        query
    )

    shape_score = shape_similarity(
        reference,
        query
    )

    combined_score = (
        orb_score * 0.7
        +
        shape_score * 0.3
    )

    return {
        "orb_score": orb_score,
        "shape_score": shape_score,
        "combined_score": combined_score
    }