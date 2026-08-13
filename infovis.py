import sys
import matplotlib.pyplot as plt

# Import the database path and graph output directory
# from the project's configuration file.
from config import (
    DATABASE_PATH,
    GRAPH_DIR
)

# Import the function used to retrieve
# attendance records for a student.
from database import (
    get_student_attendance
)


# Function to retrieve and display attendance
# information for a specific student.
def show_attendance(student_index):

    # Get attendance records for the given student
    # from the SQLite database.
    records = get_student_attendance(
        DATABASE_PATH,
        student_index
    )

    # Check whether the student has any attendance records.
    # If no records are found, display a message and stop.
    if not records:
        print(
            f"No attendance records found "
            f"for {student_index}"
        )
        return

    # Get the student's name from the first attendance record.
    student_name = records[0]["name"]

    # Extract the attendance dates from all records.
    dates = [
        record["attendance_date"]
        for record in records
    ]

    # Extract the attendance status from all records.
    values = [
        record["present"]
        for record in records
    ]

    # Calculate the total number of present sessions.
    present_count = sum(values)

    # Calculate the number of absent sessions.
    absent_count = len(values) - present_count

    # Calculate the student's attendance percentage.
    percentage = (
        present_count / len(values)
    ) * 100

    # Display the student's attendance information.
    print()

    print(
        f"Student: {student_name}"
    )

    print(
        f"Index: {student_index}"
    )

    print(
        f"Present: {present_count}"
    )

    print(
        f"Absent: {absent_count}"
    )

    print(
        f"Attendance: {percentage:.2f}%"
    )

    # Define the labels for the attendance graph.
    labels = [
        "Present",
        "Absent"
    ]

    # Define the values for each bar.
    counts = [
        present_count,
        absent_count
    ]

    # Create a new graph.
    plt.figure(
        figsize=(8, 5)
    )

    # Create a bar graph.
    plt.bar(
        labels,
        counts
    )

    # Set the graph title.
    plt.title(
        f"Attendance Summary - {student_name}"
    )

    # Set the Y-axis label.
    plt.ylabel(
        "Number of Sessions"
    )

    # Set the X-axis label.
    plt.xlabel(
        "Attendance Status"
    )

    # Automatically adjust the graph layout.
    plt.tight_layout()

    # Create the graph directory if it does not exist.
    GRAPH_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Create the output file path.
    output_file = (
        GRAPH_DIR
        / f"{student_index}_attendance.png"
    )

    # Save the graph as a PNG image.
    plt.savefig(
        output_file,
        dpi=200
    )

    # Display the location of the saved graph.
    print(
        f"Graph saved to: {output_file}"
    )

    # Display the graph.
    plt.show()


# Main function of the program.
def main():

    # Check whether exactly one student index
    # was provided through the command line.
    if len(sys.argv) != 2:
        print(
            "Usage: python infovis.py <student_index>"
        )
        return

    # Get the student index from the command line.
    student_index = sys.argv[1]

    # Call the attendance visualization function.
    show_attendance(
        student_index
    )


# Run the main function when this file
# is executed directly.
if __name__ == "__main__":
    main()