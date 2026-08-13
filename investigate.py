import sys
from pathlib import Path

from config import (
    SIGNATURE_DIR,
    OUTPUT_SIGNATURE_DIR
)

from signature_recognition.recognizer import (
    compare_signatures
)


# Initial experimental threshold.
# This value must be tested and evaluated using
# genuine matching and non-matching signatures.
SIMILARITY_THRESHOLD = 0.35


def investigate(student_index):

    reference_directory = (
        SIGNATURE_DIR / student_index
    )

    query_directory = (
        OUTPUT_SIGNATURE_DIR / student_index
    )

    if not reference_directory.exists():
        print(
            f"No reference signatures found "
            f"for {student_index}"
        )
        return

    if not query_directory.exists():
        print(
            f"No extracted signatures found "
            f"for {student_index}"
        )
        return

    reference_files = sorted(
        reference_directory.glob("*.png")
    )

    query_files = sorted(
        query_directory.glob("*.png")
    )

    if not reference_files:
        print(
            "Reference signature folder is empty."
        )
        return

    if not query_files:
        print(
            "No query signatures found."
        )
        return

    print()
    print(
        f"Signature investigation for "
        f"{student_index}"
    )
    print()

    for query in query_files:

        print(
            f"Query signature: {query.name}"
        )

        best_score = 0.0
        best_reference = None
        best_scores = None

        for reference in reference_files:

            scores = compare_signatures(
                reference,
                query
            )

            score = scores["combined_score"]

            if score > best_score:
                best_score = score
                best_reference = reference
                best_scores = scores

        print(
            f"Best reference: "
            f"{best_reference.name}"
        )

        print(
            f"ORB score: "
            f"{best_scores['orb_score']:.4f}"
        )

        print(
            f"Shape score: "
            f"{best_scores['shape_score']:.4f}"
        )

        print(
            f"Combined similarity score: "
            f"{best_score:.4f}"
        )

        if best_score >= SIMILARITY_THRESHOLD:
            print(
                "Result: SIGNATURE MATCH"
            )
        else:
            print(
                "Result: SIGNATURE DOES NOT MATCH"
            )

        print("-" * 50)


def main():

    if len(sys.argv) != 2:

        print(
            "Usage: python investigate.py "
            "<student_index>"
        )

        return

    investigate(
        sys.argv[1]
    )


if __name__ == "__main__":
    main()