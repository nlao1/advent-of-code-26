import sys
from functools import cache
from itertools import pairwise
from collections import Counter


PATTERN = "roygbv"


@cache
def find_distance(from_char: str, to_char: str):
    from_idx = PATTERN.index(from_char)
    to_idx = PATTERN.index(to_char)
    if from_idx == to_idx:
        return len(PATTERN)
    return to_idx - from_idx if to_idx > from_idx else to_idx - from_idx + 6


assert find_distance("r", "r") == 6
assert find_distance("r", "o") == 1

instructions = sys.stdin.readline().strip()
print(
    "distance traveled: ",
    find_distance("r", instructions[0])
    + sum(find_distance(a, b) for a, b in pairwise(instructions)),
)


instruction_counts = Counter(instructions)
current_position = "r"
unused_instructions = set(instruction_counts.keys())
distance = 0
while len(unused_instructions) > 0:
    farthest = max(
        unused_instructions, key=lambda insn: find_distance(current_position, insn)
    )
    count = instruction_counts.get(farthest)
    distance += find_distance(current_position, farthest) + (count - 1) * 6
    current_position = farthest
    unused_instructions.remove(farthest)


print("maximum distance possible with rearranging: ", distance)
