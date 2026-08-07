import sys
from pathlib import Path

import cv2

from config import (
    IMAGE_DIR,
    XML_PATH,
    DATABASE_PATH,
    PROCESSED_DIR,
    OUTPUT_SIGNATURE_DIR,
    create_directories
)

from image_processing.preprocessing import preprocess
from image_processing.table_detection import find_table
from image_processing.signature_detection import detect_signatures

from xml_parser import (
    load_students,
    load_batches
)

from database import (
    initialize_database,
    insert_students,
    insert_attendance
)


def print_progress(message):
    print(f"[PROCESS] {message}")


def process_sheet(
    image_path,
    output_directory,
    student_ids,
    attendance_date
):

    print_progress(
        f"Loading image: {image_path.name}"
    )

    stages = preprocess(
        image_path,
        output_directory
    )

    print_progress(
        "Image converted to grayscale."
    )

    print_progress(
        "Noise reduction completed."
    )

    print_progress(
        "Image binarization completed."
    )

    original = stages["original"]

    print_progress(
        "Detecting signing-sheet table..."
    )

    x, y, width, height = find_table(
        original
    )

    table = original[
        y:y + height,
        x:x + width
    ]

    table_output = (
        Path(output_directory)
        / "05_detected_table.jpg"
    )

    table_with_rectangle = original.copy()

    cv2.rectangle(
        table_with_rectangle,
        (x, y),
        (x + width, y + height),
        (0, 255, 0),
        3
    )

    cv2.imwrite(
        str(table_output),
        table_with_rectangle
    )

    print_progress(
        "Signing table detected."
    )

    print_progress(
        "Detecting student signatures..."
    )

    signature_results = detect_signatures(
        table
    )

    attendance_records = []

    for index, result in zip(
        student_ids,
        signature_results
    ):

        present = result["present"]

        status = (
            "PRESENT"
            if present
            else "ABSENT"
        )

        print(
            f"    {index}: {status}"
        )

        attendance_records.append({
            "student_index": index,
            "present": present
        })

        signature_directory = (
            Path(OUTPUT_SIGNATURE_DIR)
            / index
        )

        signature_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        signature_path = (
            signature_directory
            / f"{image_path.stem}.png"
        )

        cv2.imwrite(
            str(signature_path),
            result["image"]
        )

    print_progress(
        "Signature detection completed."
    )

    return attendance_records


def main():

    create_directories()

    initialize_database(
        DATABASE_PATH
    )

    students = load_students(
        XML_PATH
    )

    batches = load_batches(
        XML_PATH
    )

    insert_students(
        DATABASE_PATH,
        students
    )

    student_ids = list(
        students.keys()
    )

    print()
    print("=" * 60)
    print(" CGV STUDENT ATTENDANCE MANAGEMENT SYSTEM")
    print("=" * 60)
    print()

    for batch_number, batch in enumerate(
        batches,
        start=1
    ):

        image_path = (
            IMAGE_DIR / batch["image"]
        )

        if not image_path.exists():

            print(
                f"[WARNING] Missing image: "
                f"{image_path}"
            )

            continue

        output_directory = (
            PROCESSED_DIR
            / f"sheet_{batch_number:02d}"
        )

        print()
        print(
            f"Processing batch {batch_number}"
        )
        print(
            f"Date: {batch['date']}"
        )

        records = process_sheet(
            image_path,
            output_directory,
            student_ids,
            batch["date"]
        )

        insert_attendance(
            DATABASE_PATH,
            batch["date"],
            batch["image"],
            records
        )

        print_progress(
            "Attendance stored in SQLite."
        )

    print()
    print("=" * 60)
    print("PROCESSING COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()