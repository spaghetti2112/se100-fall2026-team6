"""activity_data.py
Reading, checking, formatting and saving data for the Campus Activity Data Analyzer.

A valid record is a tuple: (student_id, activity, category, hours)
An invalid record is a tuple: (line_number, line_text, reason)

This file reads the data file, checks every line, formats a record as text,
and writes the summary report. It never asks the user for anything.
"""

import math

from activity_analysis import (
    calculate_statistics,
    find_highest_record,
    count_categories,
    find_unique_students,
)

REPORT_FILENAME = "activity_summary.txt"
FIELD_COUNT = 4


def check_line(fields):
    """Return the reason a line is invalid, or "" if the line is valid.

    fields is the line already cut at each comma.
    """
    if len(fields) != FIELD_COUNT:
        return "Wrong number of fields"
    if fields[0].strip() == "" or fields[1].strip() == "" or fields[2].strip() == "":
        return "Empty field"
    # Number-conversion boundary: float() raises ValueError for text like "abc".
    try:
        hours = float(fields[3].strip())
    except ValueError:
        return "Hours is not a number"
    # float() also accepts the text "nan" and "inf", which are not real hours.
    if math.isnan(hours) or math.isinf(hours):
        return "Hours is not a number"
    if hours <= 0:
        return "Hours must be greater than zero"
    return ""


def read_file(filename):
    """Read the data file. Return (loaded, valid_records, invalid_records).

    loaded is False if the file could not be opened.
    """
    valid_records = []
    invalid_records = []
    # File boundary: a missing or unreadable file raises OSError.
    try:
        file = open(filename, "r", encoding="utf-8")
    except OSError:
        return (False, valid_records, invalid_records)
    line_number = 0
    try:
        for line in file:
            line_number = line_number + 1
            line = line.strip()
            if line_number > 1 and line != "":      # skip the header and blank lines
                fields = line.split(",")
                reason = check_line(fields)
                if reason == "":
                    student_id = fields[0].strip()
                    activity = fields[1].strip()
                    category = fields[2].strip()
                    hours = float(fields[3].strip())
                    valid_records.append((student_id, activity, category, hours))
                else:
                    invalid_records.append((line_number, line, reason))
    except UnicodeDecodeError:
        # The file is not readable text.
        file.close()
        return (False, [], [])
    file.close()
    return (True, valid_records, invalid_records)


def format_record(record):
    """Return one record as a single line of text, hours to 2 decimal places."""
    student_id, activity, category, hours = record
    return student_id + " | " + activity + " | " + category + " | " + f"{hours:.2f}"


def save_report(valid_records, invalid_records):
    """Write the summary report. Return True if saved, False if it could not be."""
    count, total, average = calculate_statistics(valid_records)
    counts = count_categories(valid_records)
    unique = find_unique_students(valid_records)

    lines = []
    lines.append("Valid records: " + str(count))
    lines.append("Invalid records: " + str(len(invalid_records)))
    lines.append("Total hours: " + f"{total:.2f}")
    lines.append("Average hours: " + f"{average:.2f}")
    if count > 0:
        best = find_highest_record(valid_records)
        lines.append("Highest hours: " + format_record(best))
    else:
        lines.append("Highest hours: none")
    lines.append("Records per category:")
    for category in counts:
        lines.append("  " + category + ": " + str(counts[category]))
    lines.append("Unique students: " + str(len(unique)))
    if len(invalid_records) == 0:
        lines.append("Invalid lines: none")
    else:
        lines.append("Invalid lines:")
        for item in invalid_records:
            line_number, text, reason = item
            lines.append("  Line " + str(line_number) + ": " + text + " -> " + reason)

    # File boundary: the report file may not be writable.
    try:
        file = open(REPORT_FILENAME, "w", encoding="utf-8")
    except OSError:
        return False
    try:
        for line in lines:
            file.write(line + "\n")
    except OSError:
        file.close()
        return False
    file.close()
    return True
