import sys
from functools import cache

info = sys.stdin.readlines()

seed = info[0].split(":")[-1].strip()
password_start_index = int(info[1].split(":")[-1].strip())
password_length = int(info[2].split(":")[-1].strip())
print(seed, password_start_index, password_length)


def part1():
    last_indexed_slice_width = 1
    last_indexed_position = 0
    curr_password_seed = seed
    while len(curr_password_seed) < password_start_index + password_length:
        next_seed_component = curr_password_seed[
            last_indexed_position : last_indexed_position + last_indexed_slice_width
        ][::-1]
        curr_password_seed += next_seed_component
        last_indexed_position += 1
        last_indexed_slice_width += 1

    print(
        "part 1:",
        curr_password_seed[
            password_start_index - 1 : password_start_index + password_length - 1
        ],
    )


@cache
def trace_position_until_known(index: int):
    # it's triangular number + seed length
    # i gave up trying to implement
    pass
