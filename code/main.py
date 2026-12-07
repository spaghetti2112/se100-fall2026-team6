"""main.py
Menu program for the Campus Activity Data Analyzer.

Starts the program, shows the menu, reads the user's choices and displays
results. The reading, checking and calculating are done by functions
imported from activity_data.py and activity_analysis.py.
"""

from activity_data import read_file, format_record, save_report
from activity_analysis import (
    search_by_student_id,
    filter_by_category,
    calculate_statistics,
    find_highest_record,
    count_categories,
    find_unique_students,
)

MENU = """
===== Campus Activity Data Analyzer =====
1. Display all valid records
2. Search by student ID
3. Filter by category
4. Display participation statistics
5. Display category counts and unique students
6. Display invalid records
7. Save summary report
8. Exit"""

RECORD_HEADING = "Student ID | Activity | Category | Hours"


def show_records(records):
    """Display a list of records under a heading, or a message if it is empty."""
    if len(records) == 0:
        print("No records found.")
    else:
        print(RECORD_HEADING)
        print("-" * len(RECORD_HEADING))
        for record in records:
            print(format_record(record))


def show_statistics(records):
    """Display count, total, average and the highest-hours record."""
    count, total, average = calculate_statistics(records)
    print("Valid records:", count)
    if count == 0:
        print("No valid records, so there are no statistics.")
    else:
        print("Total hours:", f"{total:.2f}")
        print("Average hours:", f"{average:.2f}")
        best = find_highest_record(records)
        print("Highest hours:", format_record(best))


def show_category_counts(records):
    """Display the number of records in each category and the unique students."""
    counts = count_categories(records)
    if len(counts) == 0:
        print("No valid records, so there are no categories.")
    for category in counts:
        print(category + ":", counts[category])
    print("Unique students:", len(find_unique_students(records)))


def show_invalid_records(invalid_records):
    """Display every rejected line with its line number and reason."""
    if len(invalid_records) == 0:
        print("No invalid records.")
    else:
        for item in invalid_records:
            line_number, text, reason = item
            print("Line", line_number, "|", text, "|", reason)


def main():
    filename = input("Enter the data file name: ").strip()
    loaded, valid_records, invalid_records = read_file(filename)
    if loaded:
        print("Valid records:", len(valid_records))
        print("Invalid records:", len(invalid_records))
        print(MENU)
        choice = input("Choose 1-8: ").strip()
        while choice != "8":
            if choice == "1":
                show_records(valid_records)
            elif choice == "2":
                student_id = input("Enter the student ID: ")
                show_records(search_by_student_id(valid_records, student_id))
            elif choice == "3":
                category = input("Enter the category: ")
                show_records(filter_by_category(valid_records, category))
            elif choice == "4":
                show_statistics(valid_records)
            elif choice == "5":
                show_category_counts(valid_records)
            elif choice == "6":
                show_invalid_records(invalid_records)
            elif choice == "7":
                if save_report(valid_records, invalid_records):
                    print("Report saved to activity_summary.txt.")
                else:
                    print("Report could not be saved.")
            else:
                print("Invalid choice. Please enter a number from 1 to 8.")
            print(MENU)
            choice = input("Choose 1-8: ").strip()
        print("Goodbye.")
    else:
        print("File not found.")


if __name__ == "__main__":
    main()
