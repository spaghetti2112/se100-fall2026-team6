"""activity_analysis.py
Search, filter, statistics and counting for the Campus Activity Data Analyzer.

A valid record is a tuple: (student_id, activity, category, hours)
  - student_id, activity, category are text
  - hours is a number

These functions only calculate and return values. They never print,
so all display work stays in main.py.
"""


def search_by_student_id(records, wanted_id):
    """Linear search: return every record whose complete student ID matches."""
    matches = []
    wanted_id = wanted_id.strip()
    for record in records:
        student_id, activity, category, hours = record
        if student_id == wanted_id:
            matches.append(record)
    return matches


def filter_by_category(records, wanted):
    """Filter: return every record of one category (capital/small letters ignored)."""
    matches = []
    wanted = wanted.strip().upper()
    for record in records:
        student_id, activity, category, hours = record
        if category.upper() == wanted:
            matches.append(record)
    return matches


def calculate_statistics(records):
    """Accumulator + counter: return (count, total_hours, average_hours).

    If there are no records the average is 0.0, so there is no division by zero.
    """
    count = 0
    total = 0.0
    for record in records:
        student_id, activity, category, hours = record
        count = count + 1
        total = total + hours
    if count > 0:
        average = total / count
    else:
        average = 0.0
    return (count, total, average)


def find_highest_record(records):
    """Maximum: return the record with the most hours.

    Only call this when records is not empty.
    If two records have the same hours, the first one found is kept.
    """
    highest = records[0]
    for record in records:
        student_id, activity, category, hours = record
        if hours > highest[3]:
            highest = record
    return highest


def count_categories(records):
    """Tally: return a dictionary {CATEGORY IN CAPITALS: number of records}."""
    counts = {}
    for record in records:
        student_id, activity, category, hours = record
        name = category.upper()
        if name in counts:
            counts[name] = counts[name] + 1
        else:
            counts[name] = 1
    return counts


def find_unique_students(records):
    """Set: return the set of student IDs, each kept once."""
    students = set()
    for record in records:
        student_id, activity, category, hours = record
        students.add(student_id)
    return students
