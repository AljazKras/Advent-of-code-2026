
import numpy as np

pattern = "roygbv"

instructions = list(open("day2_input.txt").read().strip())

mapp = {l: i for i, l in enumerate(pattern)}

instructions_index = [1] + [mapp[c] + 1 for c in instructions]

diff = np.diff((instructions_index)) % 6

part1_sol = np.sum(np.where(diff == 0, 6, diff))

number, value = np.unique(instructions_index[1:], return_counts=True)
sortedl = np.roll(np.sort(instructions_index)[::-1], value[0] + 1)

diff = np.diff((sortedl)) % 6
part2_sol = np.sum(np.where(diff == 0, 6, diff))

print(f"Part 1: {part1_sol}, Part 2: {part2_sol}")
