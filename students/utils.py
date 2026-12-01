def calculate_percentage(obtained_marks, total_marks):
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")

    return (obtained_marks / total_marks) * 100


def get_student_display_name(first_name, last_name):
    return f"{first_name} {last_name}".strip()