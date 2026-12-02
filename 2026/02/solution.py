from pathlib import Path

char_ordinals = {c: i for i, c in enumerate("roygbv")}
chars = Path("2026/02/input.txt").read_text().strip()
ords = [char_ordinals[char] for char in chars]


def get_distance(current: int, ordinal: int) -> int:
    return (ordinal - current - 1) % 6 + 1


assert get_distance(0, 1) == 1
assert get_distance(1, 4) == 3
assert get_distance(4, 4) == 6
assert get_distance(4, 5) == 1
assert get_distance(5, 4) == 5


def print_total_distance(ords: list[int]) -> None:

    current = 0
    total_distance = 0

    for ordinal in ords:
        total_distance += get_distance(current, ordinal)
        current = ordinal

    print(total_distance)


# Part 1
print_total_distance(ords)

# Part 2
ords = sorted(ords, key=lambda x: (x - 1) % 6, reverse=True)
print_total_distance(ords)
