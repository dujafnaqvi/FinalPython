"""
Course: CS 142
Term: Fall 2026
Assignment: Final Exam
Student Name: Duja
Date: 12/16/2026

Program Description:
    This program asks the user for the number of rows and columns,
    generates a 2D list of random integers, and displays the matrix
    along with row, column, and overall statistics.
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
    """Prompt until the user enters a valid integer dimension."""
    while True:
        try:
            value = int(input(prompt))

            if MIN_DIMENSION <= value <= MAX_DIMENSION:
                return value

            print(f"Enter a number from {MIN_DIMENSION} to {MAX_DIMENSION}.")
        except ValueError:
            print("Please enter a valid integer.")


def generate_matrix(rows: int, cols: int) -> list[list[int]]:
    """Construct a 2D list of random integers."""
    matrix = []

    for i in range(rows):
        row = []

        for j in range(cols):
            row.append(random.randint(RANDOM_MIN, RANDOM_MAX))

        # Each row is a separate list, preventing reference aliasing.
        matrix.append(row)

    return matrix


# ==============================================================================
# REQUIRED FUNCTIONS
# ==============================================================================
def get_total(matrix: list[list[int]]) -> int:
    """Return the total sum of all values in the 2D matrix."""
    total = 0

    for row in matrix:
        for value in row:
            total += value

    return total


def get_average(matrix: list[list[int]]) -> float:
    """Return the overall average of all values in the 2D matrix."""
    if not matrix or not matrix[0]:
        return 0.0

    total = get_total(matrix)
    return total / (len(matrix) * len(matrix[0]))


def get_row_total(matrix: list[list[int]], row_index: int) -> int:
    """Return the total sum of values in the specified row."""
    total = 0

    for value in matrix[row_index]:
        total += value

    return total


def get_column_total(matrix: list[list[int]], col_index: int) -> int:
    """Return the total sum of values in the specified column."""
    total = 0

    for row in matrix:
        total += row[col_index]

    return total


def get_highest_in_row(matrix: list[list[int]], row_index: int) -> int:
    """Return the highest value in the specified row."""
    highest = matrix[row_index][0]

    for value in matrix[row_index]:
        if value > highest:
            highest = value

    return highest


def get_lowest_in_row(matrix: list[list[int]], row_index: int) -> int:
    """Return the lowest value in the specified row."""
    lowest = matrix[row_index][0]

    for value in matrix[row_index]:
        if value < lowest:
            lowest = value

    return lowest


# ==============================================================================
# HELPER FUNCTIONS (FOR COLUMN METRICS)
# ==============================================================================
def get_highest_in_column(matrix: list[list[int]], col_index: int) -> int:
    """Return the highest value in the specified column."""
    highest = matrix[0][col_index]

    for row in matrix:
        if row[col_index] > highest:
            highest = row[col_index]

    return highest


def get_lowest_in_column(matrix: list[list[int]], col_index: int) -> int:
    """Return the lowest value in the specified column."""
    lowest = matrix[0][col_index]

    for row in matrix:
        if row[col_index] < lowest:
            lowest = row[col_index]

    return lowest


# ==============================================================================
# DASHBOARD DISPLAY FUNCTIONS
# ==============================================================================
def display_banner(title: str) -> None:
    """Display a centered section heading."""
    width = BANNER_WIDTH
    print()
    print("=" * width)
    print(f"{title:^{width}}")
    print("=" * width)


def display_matrix(matrix: list[list[int]]) -> None:
    """Display the matrix with aligned columns, borders, and labels."""
    display_banner("MATRIX")

    cols = len(matrix[0])
    border = "+" + ("-" * CELL_WIDTH + "+") * (cols + 1)

    print(border)
    print(f"|{'Row':^{CELL_WIDTH}}|", end="")

    for j in range(cols):
        label = f"C{j + 1}"
        print(f"{label:^{CELL_WIDTH}}|", end="")

    print()
    print(border)

    for i in range(len(matrix)):
        label = f"R{i + 1}"
        print(f"|{label:^{CELL_WIDTH}}|", end="")

        for value in matrix[i]:
            print(f"{value:^{CELL_WIDTH}}|", end="")

        print()
        print(border)


def display_row_metrics(matrix: list[list[int]]) -> None:
    """Display the lowest, highest, and average values for each row."""
    display_banner("ROW STATISTICS")
    print(f"{'Row':>10}{'Lowest':>12}{'Highest':>12}{'Average':>12}")
    print("-" * METRICS_WIDTH)

    for i in range(len(matrix)):
        lowest = get_lowest_in_row(matrix, i)
        highest = get_highest_in_row(matrix, i)
        average = get_row_total(matrix, i) / len(matrix[i])

        print(f"{i + 1:>10}{lowest:>12}{highest:>12}{average:>12.2f}")


def display_column_metrics(matrix: list[list[int]]) -> None:
    """Display the lowest, highest, and average values for each column."""
    display_banner("COLUMN STATISTICS")
    print(f"{'Column':>10}{'Lowest':>12}{'Highest':>12}{'Average':>12}")
    print("-" * METRICS_WIDTH)

    for j in range(len(matrix[0])):
        lowest = get_lowest_in_column(matrix, j)
        highest = get_highest_in_column(matrix, j)
        average = get_column_total(matrix, j) / len(matrix)

        print(f"{j + 1:>10}{lowest:>12}{highest:>12}{average:>12.2f}")


def display_overall_summary(matrix: list[list[int]]) -> None:
    """Display the matrix dimensions, grand total, and overall average."""
    display_banner("ARRAY SUMMARY")

    rows = len(matrix)
    cols = len(matrix[0])

    print(f"{'Rows':<18}: {rows}")
    print(f"{'Columns':<18}: {cols}")
    print(f"{'Total Elements':<18}: {rows * cols}")
    print(f"{'Grand Total':<18}: {get_total(matrix)}")
    print(f"{'Overall Average':<18}: {get_average(matrix):.2f}")
    print("=" * BANNER_WIDTH)


# ==============================================================================
# MAIN PROGRAM ENTRY POINT
# ==============================================================================
def main() -> None:
    """Coordinate user input, matrix generation, analytics, and output."""
    print("=== MATRIX ANALYTICS DASHBOARD ===")

    # 1. Get validated dimensions from the user
    rows = get_valid_dimension("Enter Number of Rows    : ")
    cols = get_valid_dimension("Enter Number of Columns : ")

    # 2. Generate the dynamic 2D list
    matrix = generate_matrix(rows, cols)

    # 3. Display the formatted matrix and analytics dashboard
    display_matrix(matrix)
    display_row_metrics(matrix)
    display_column_metrics(matrix)
    display_overall_summary(matrix)


if __name__ == "__main__":
    main()
