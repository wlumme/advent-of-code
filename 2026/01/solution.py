from pathlib import Path

n_counts = {}

for line in Path("2026/01/input.txt").read_text().splitlines():
    n = int(line)
    if n in n_counts:
        n_counts[n] += 1
    else:
        n_counts[n] = 1

n_counts = sorted(n_counts.items(), key=lambda x: x[1], reverse=True)
part_1_output = n_counts[0][0] * n_counts[1][0] * n_counts[2][0]
print(part_1_output)

part_2_output = n_counts[-1][0] * n_counts[-2][0] * n_counts[-3][0]
print(part_2_output)
