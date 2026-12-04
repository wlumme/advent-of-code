from solution import get_shortest_instruction_len

for barcode, expected in [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]:
    actual = get_shortest_instruction_len(barcode)
    assert actual == expected, f"{barcode=}\n{expected=}\n{actual=}"
