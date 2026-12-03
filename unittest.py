def solve(row):
    if row == n:
        return True

    for col in range(n):
        if col not in cols and row-col not in diag1 and row+col not in diag2:

            board[row][col] = 'Q'

            cols.add(col)
            diag1.add(row-col)
            diag2.add(row+col)

            if solve(row+1):
                return True

            board[row][col] = '.'

            cols.remove(col)
            diag1.remove(row-col)
            diag2.remove(row+col)

    return False


n = 4

board = [['.' for _ in range(n)] for _ in range(n)]

cols = set()
diag1 = set()
diag2 = set()

if solve(0):
    for row in board:
        print(' '.join(row))
else:
    print("No solution")