from pathlib import Path


def get_tree_xys(input_text: str) -> set[tuple[int, int]]:
    return {
        (x, y)
        for y, line in enumerate(input_text.splitlines())
        for x, char in enumerate(line)
        if char == "#"
    }


def count_squares(tree_xys: set[tuple[int, int]]) -> int:

    x_max = max(x for x, _ in tree_xys)
    y_max = max(y for _, y in tree_xys)

    square_count = 0

    for x_left, y_top in tree_xys:
        for d in range(1, min(x_max - x_left, y_max - y_top) + 1):
            x_right = x_left + d
            y_bottom = y_top + d

            corners = {(x_right, y_top), (x_left, y_bottom), (x_right, y_bottom)}

            if corners <= tree_xys:
                square_count += 1

    return square_count


def count_rotated_squares(tree_xys: set[tuple[int, int]]) -> int:

    x_max = max(x for x, _ in tree_xys)
    y_max = max(y for _, y in tree_xys)

    square_count = 0

    for xtl, ytl in tree_xys:
        for dx in range(1, x_max - xtl + 1):
            for dy in range(y_max - ytl + 1):
                xtr = xtl + dx
                ytr = ytl + dy

                xbr = xtr - dy
                ybr = ytr + dx

                xbl = xbr - dx
                ybl = ybr - dy

                corners = {(xtr, ytr), (xbr, ybr), (xbl, ybl)}

                if corners <= tree_xys:
                    square_count += 1

    return square_count


if __name__ == "__main__":
    input_text = Path("2026/03/input.txt").read_text()
    tree_xys = get_tree_xys(input_text)

    part_1 = count_squares(tree_xys)
    print(part_1)

    part_2 = count_rotated_squares(tree_xys)
    print(part_2)
