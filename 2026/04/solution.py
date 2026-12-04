from pathlib import Path


def get_shortest_instruction_len(barcode: str) -> int:
    for instruction_len in range(1, len(barcode)):
        instruction = ["?"] * instruction_len

        for barcode_index, barcode_char in enumerate(barcode):
            instruction_index = barcode_index % instruction_len
            instruction_char = instruction[instruction_index]

            if barcode_char in (instruction_char, "?"):
                continue

            if instruction_char == "?":
                instruction[instruction_index] = barcode_char
                continue

            break

        else:
            return instruction_len

    return len(barcode)


if __name__ == "__main__":
    input_text = Path("2026/04/input.txt").read_text().strip().splitlines()

    # Part 1
    total_len = 0
    for barcode in input_text:
        total_len += get_shortest_instruction_len(barcode)
    print(total_len)

    # Part 2
    barcode = "".join(input_text)
    total_len = get_shortest_instruction_len(barcode)
    print(total_len)
