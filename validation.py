from datetime import datetime


def validate_task_title(title):
    if title is None or len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    return True


def validate_task_description(description):
    if description is None or len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    return True


def validate_due_date(due_date):
    if due_date is None or len(due_date.strip()) != 10:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    if len(due_date.split("-")) != 3:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    return True