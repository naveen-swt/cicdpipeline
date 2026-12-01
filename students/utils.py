def calculate_percentage(obtained_marks, total_marks):
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")

    return (obtained_marks / total_marks) * 100