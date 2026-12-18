"""
Course: CS 142
Term: Fall 2026
Assignment: Final Exam - AI Reviewed Version
Student Name: Duja Naqvi
Date: 12/16/2026

Program Description:
    This program dynamically generates a two-dimensional list of random
    integers based on user input. It displays the matrix in a formatted
    dashboard and calculates row, column, and overall statistical metrics.
"""

import random

# ==============================================================================
# NAMED CONSTANTS
# ==============================================================================
MIN_DIMENSION: int = 1
MAX_DIMENSION: int = 20
RANDOM_MIN: int = 1
RANDOM_MAX: int = 99
CELL_WIDTH: int = 6
BANNER_WIDTH: int = 62
METRICS_WIDTH: int = 46


# ==============================================================================
# INPUT VALIDATION & MATRIX GENERATION
# ==============================================================================
def get_valid_dimension(prompt: str) -> int:
    """Prompt the user until a valid integer dimension is entered."""

    while True:
        try:
            value = int(input(prompt))

            if MIN_DIMENSION <= value <= MAX_DIMENSION:
                return value

            print(f"Please enter a number between "
                  f"{MIN_DIMENSION} and {MAX_DIMENSION}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def generate_matrix(rows: int, cols: int) -> list[list[int]]:
    """Generate a 2D list of random integers without reference aliasing."""

    return [
        [random.randint(RANDOM_MIN, RANDOM_MAX) for _ in range(cols)]
        for _ in range(rows)
    ]


# ==============================================================================
# REQUIRED FUNCTIONS
# ==============================================================================
def get_total(matrix: list[list[int]]) -> int:
    """Return the total sum of all values in the 2D matrix."""

    return sum(sum(row) for row in matrix)


def get_average(matrix: list[list[int]]) -> float:
    """Return the overall average of all values in the matrix."""

    total_elements = sum(len(row) for row in matrix)

    # Prevent division by zero if the matrix contains no elements.
    if total_elements == 0:
        return 0.0

    return get_total(matrix) / total_elements


def get_row_total(matrix: list[list[int]], row_index: int) -> int:
    """Return the total sum of values in the specified row."""

    return sum(matrix[row_index])


def get_column_total(matrix: list[list[int]], col_index: int) -> int:
    """Return the total sum of values in the specified column."""

    return sum(row[col_index] for row in matrix)


def get_highest_in_row(matrix: list[list[int]], row_index: int) -> int:
    """Return the highest value in the specified row."""

    return max(matrix[row_index])


def get_lowest_in_row(matrix: list[list[int]], row_index: int) -> int:
    """Return the lowest value in the specified row."""

    return min(matrix[row_index])


# ==============================================================================
# HELPER FUNCTIONS (FOR COLUMN METRICS)
# ==============================================================================
def get_highest_in_column(matrix: list[list[int]], col_index: int) -> int:
    """Return the highest value in the specified column."""

    return max(row[col_index] for row in matrix)


def get_lowest_in_column(matrix: list[list[int]], col_index: int) -> int:
    """Return the lowest value in the specified column."""

    return min(row[col_index] for row in matrix)


# ==============================================================================
# DASHBOARD DISPLAY FUNCTIONS
# ==============================================================================
def display_banner(title: str, width: int = BANNER_WIDTH) -> None:
    """Display a centered heading for each dashboard section."""

    print()
    print("=" * width)
    print(f"{title:^{width}}")
    print("=" * width)


def display_matrix(matrix: list[list[int]]) -> None:
    """Display the matrix in a formatted grid with row and column labels."""

    cols = len(matrix[0])

    # Create borders based on the number of columns.
    border = "+" + ("-" * CELL_WIDTH + "+") * (cols + 1)

    # Adjust the banner width to accommodate larger matrices.
    display_banner("MATRIX", max(BANNER_WIDTH, len(border)))

    # Create and display column labels.
    column_labels = "".join(
        f"{'C' + str(j + 1):^{CELL_WIDTH}}|"
        for j in range(cols)
    )

    print(border)
    print(f"|{'Row':^{CELL_WIDTH}}|{column_labels}")
    print(border)

    # Display each row and its corresponding values.
    for i, row in enumerate(matrix, start=1):

        row_label = f"R{i}"

        row_values = "".join(
            f"{value:^{CELL_WIDTH}}|" for value in row
        )

        print(f"|{row_label:^{CELL_WIDTH}}|{row_values}")
        print(border)


def display_metrics_header(first_column: str) -> None:
    """Display a reusable header for the statistical tables."""

    print(f"{first_column:>10}"
          f"{'Lowest':>12}"
          f"{'Highest':>12}"
          f"{'Average':>12}")

    print("-" * METRICS_WIDTH)


def display_row_metrics(matrix: list[list[int]]) -> None:
    """Display the lowest, highest, and average values for each row."""

    display_banner("ROW STATISTICS")
    display_metrics_header("Row")

    for i, row in enumerate(matrix):

        lowest = get_lowest_in_row(matrix, i)
        highest = get_highest_in_row(matrix, i)
        average = get_row_total(matrix, i) / len(row)

        print(f"{i + 1:>10}"
              f"{lowest:>12}"
              f"{highest:>12}"
              f"{average:>12.2f}")


def display_column_metrics(matrix: list[list[int]]) -> None:
    """Display the lowest, highest, and average values for each column."""

    display_banner("COLUMN STATISTICS")
    display_metrics_header("Column")

    for j in range(len(matrix[0])):

        lowest = get_lowest_in_column(matrix, j)
        highest = get_highest_in_column(matrix, j)
        average = get_column_total(matrix, j) / len(matrix)

        print(f"{j + 1:>10}"
              f"{lowest:>12}"
              f"{highest:>12}"
              f"{average:>12.2f}")


def display_overall_summary(matrix: list[list[int]]) -> None:
    """Display matrix dimensions, total elements, and overall statistics."""

    display_banner("ARRAY SUMMARY")

    rows = len(matrix)
    cols = len(matrix[0])
    total_elements = rows * cols

    grand_total = get_total(matrix)
    overall_average = get_average(matrix)

    print(f"{'Rows':<18}: {rows}")
    print(f"{'Columns':<18}: {cols}")
    print(f"{'Total Elements':<18}: {total_elements}")
    print(f"{'Grand Total':<18}: {grand_total}")
    print(f"{'Overall Average':<18}: {overall_average:.2f}")

    print("=" * BANNER_WIDTH)


# ==============================================================================
# MAIN PROGRAM ENTRY POINT
# ==============================================================================
def main() -> None:
    """Coordinate user input, matrix generation, analytics, and output."""

    display_banner("MATRIX ANALYTICS DASHBOARD")

    # 1. Get validated dimensions from the user.
    rows = get_valid_dimension("Enter Number of Rows    : ")
    cols = get_valid_dimension("Enter Number of Columns : ")

    # 2. Generate the dynamic 2D list.
    matrix = generate_matrix(rows, cols)

    # 3. Display the formatted matrix and analytics dashboard.
    display_matrix(matrix)
    display_row_metrics(matrix)
    display_column_metrics(matrix)
    display_overall_summary(matrix)


if __name__ == "__main__":
    main()
