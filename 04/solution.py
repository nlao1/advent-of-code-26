import sys
from itertools import product
from collections import Counter

barcodes = [l.strip() for l in sys.stdin.readlines() if l]

valid_colors = ["r", "o", "y", "g", "b", "v"]


def calculate_minimum_instructions_for_barcode(barcode: str) -> int:

    if all(x == "?" for x in barcode):
        return 1

    def _part_1(barcode):
        # insns[i % len(insns)] == barcode[i]
        # '?' are blank constraints

        # iterate through all possible things, discard the ones that don't work and iterate through length of the barcodes
        if all(x == "?" for x in barcode):
            return 1
        counter = Counter(barcode)
        if len(counter) == 2 and "?" in counter:
            return 1

        # i think we can make this faster
        for insns_length in range(1, len(barcode) + 1):
            for insns in product(valid_colors, repeat=insns_length):
                if all(
                    c == "?" or insns[i % insns_length] == c
                    for i, c in enumerate(barcode)
                ):
                    return insns_length

        raise ValueError("could not find solution", barcode)

    # return _part_1(barcode)
    for insns_length in range(1, len(barcode) + 1):
        """
        basically in the above code we were solving for the actual thing, but
        you only need to know if it's possible or not, which you can do by
        counting how many colors want to share the same spot in the
        instructions list
        """
        mods = {i: set() for i in range(insns_length)}
        for i, c in enumerate(barcode):
            if c != "?":
                mods[i % insns_length].add(c)
        if all(len(s) <= 1 for s in mods.values()):
            return insns_length

    raise ValueError("could not find solution", barcode)


print(
    "part 1:",
    sum(calculate_minimum_instructions_for_barcode(barcode) for barcode in barcodes),
)


print("part 2:", calculate_minimum_instructions_for_barcode("".join(barcodes)))
