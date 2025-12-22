with open("4.in", "r") as f:
    input = []
    for line in f:
        input.append(list(line.rstrip()))

directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
total_removed = 0
while True:
    accessible_pos = []
    for row in range(len(input)):
        for col in range(len(input[row])):
            if input[row][col] == "@":
                neighbour_count = 0
                for r, c in directions:
                    check_row, check_col = row + r, col + c
                    if 0 <= check_row < len(input) and 0 <= check_col < len(input[row]):
                        if input[check_row][check_col] == "@":
                            neighbour_count += 1
                if neighbour_count < 4:
                    accessible_pos.append((row, col))

    for row, col in accessible_pos:
        input[row][col] = "."

    total_removed += len(accessible_pos)

    if not (accessible_pos):
        break

print(total_removed)
