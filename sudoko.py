# Beautiful Sudoku Solver with a terminal UI
from colorama import Fore, Style, init

init(autoreset=True)  # Automatically reset colors after each print

def print_grid(grid):
    """Print the Sudoku grid in a visually appealing way"""
    print(Fore.CYAN + "╔═══════╦═══════╦═══════╗")
    for i in range(9):
        print(Fore.CYAN + "║", end=" ")
        for j in range(9):
            if grid[i][j] == 0:
                print(Fore.YELLOW + ".", end=" ")
            else:
                print(Fore.GREEN + str(grid[i][j]), end=" ")
            if (j + 1) % 3 == 0:
                print(Fore.CYAN + "║", end=" ")
        print()
        if (i + 1) % 3 == 0 and i != 8:
            print(Fore.CYAN + "╠═══════╬═══════╬═══════╣")
    print(Fore.CYAN + "╚═══════╩═══════╩═══════╝")

def is_safe(grid, row, col, num):
    """Check if it's safe to place num in the given row, column, and box"""
    if num in grid[row]:
        return False
    if num in [grid[i][col] for i in range(9)]:
        return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False
    return True

def solve_sudoku(grid):
    """Solve Sudoku using backtracking"""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                for num in range(1, 10):
                    if is_safe(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0  # Backtrack
                return False
    return True

# Example Sudoku (0 = empty)
sudoku_grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print(Fore.MAGENTA + "\n🔹 Unsolved Sudoku 🔹\n")
print_grid(sudoku_grid)

if solve_sudoku(sudoku_grid):
    print(Fore.MAGENTA + "\n✅ Solved Sudoku 🔹\n")
    print_grid(sudoku_grid)
else:
    print(Fore.RED + "\n❌ No solution exists for this Sudoku.")
