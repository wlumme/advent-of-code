from pathlib import Path

id_counts = {}

for id in Path("2026/01/input.txt").read_text().splitlines():
    id = int(id)
    if id in id_counts:
        id_counts[id] += 1
    else:
        id_counts[id] = 1

id_counts = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)
part_1_output = id_counts[0][0] * id_counts[1][0] * id_counts[2][0]
print(part_1_output)

part_2_output = id_counts[-1][0] * id_counts[-2][0] * id_counts[-3][0]
print(part_2_output)

