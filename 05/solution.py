from typing import Self
from dataclasses import dataclass
from enum import Enum
import sys
from itertools import product, chain
import re

MAX_BUTTON_PRESSES = 3


class OperationType(Enum):
    NUM = 0
    MULT = 1
    DIV = 2
    MAP = 3
    OCT = 4
    BKSP = 5


@dataclass
class Operation:
    operation_type: OperationType
    operation_arg1: int | str | None = None
    operation_arg2: int | str | None = None

    @classmethod
    def from_str(cls, operation_str: str) -> Self:

        oct = "[oct]"
        bksp = "[bksp]"
        if match := re.match(r"\[(\d)\]", operation_str):
            return cls(OperationType.NUM, int(match.group(1)))
        elif match := re.match(r"\[\*(\d)\]", operation_str):
            return cls(OperationType.MULT, int(match.group(1)))
        elif match := re.match(r"\[\/(\d)\]", operation_str):

            return cls(OperationType.DIV, int(match.group(1)))
        elif match := re.match(r"\[(\d)->(\d)\]", operation_str):
            return cls(OperationType.MAP, match.group(1), match.group(2))
        elif operation_str == oct:
            return cls(OperationType.OCT)
        elif operation_str == bksp:
            return cls(OperationType.BKSP)
        else:
            raise ValueError(f"could not parse string {operation_str}")

    def eval(self, curr_microwave_value: int) -> int:
        match self.operation_type:
            case OperationType.NUM:
                return int(str(curr_microwave_value) + str(self.operation_arg1))
            case OperationType.MULT:
                return curr_microwave_value * self.operation_arg1
            case OperationType.DIV:
                return curr_microwave_value // self.operation_arg1
            case OperationType.MAP:
                return int(
                    "".join(
                        list(
                            self.operation_arg2 if c == self.operation_arg1 else c
                            for c in str(curr_microwave_value)
                        )
                    )
                )

            case OperationType.OCT:
                return int(oct(curr_microwave_value)[2:])
            case OperationType.BKSP:
                new_state_str = str(curr_microwave_value)[:-1]
                return 0 if len(new_state_str) == 0 else int(new_state_str)

    def __repr__(self) -> str:
        match self.operation_type:
            case OperationType.NUM:
                return f"[{self.operation_arg1}]"

            case OperationType.MULT:
                return f"[*{self.operation_arg1}]"
            case OperationType.DIV:
                return f"[/{self.operation_arg1}]"
            case OperationType.MAP:
                return f"[{self.operation_arg1}->{self.operation_arg2}]"
            case OperationType.OCT:
                return f"[oct]"
            case OperationType.BKSP:
                return f"[bksp]"


# assert Operation("[9]").operation_type == OperationType.NUM
# assert Operation("[*9]").operation_type == OperationType.MULT
# assert Operation("[/9]").operation_type == OperationType.DIV
# assert Operation("[1->9]").operation_type == OperationType.MAP
# assert Operation("[oct]").operation_type == OperationType.OCT
# assert Operation("[bksp]").operation_type == OperationType.BKSP

# assert Operation(OperationType.OCT).eval(123) == 173
# assert Operation(OperationType.NUM, 1).eval(0) == 1


possible_operations = [Operation.from_str(s) for s in sys.stdin.readline().split()]

unique_achievable_values = set()

# power set
for operations in chain.from_iterable(
    product(possible_operations, repeat=r) for r in range(MAX_BUTTON_PRESSES + 1)
):
    curr_state = 0
    for operation in operations:
        curr_state = operation.eval(curr_state)

    unique_achievable_values.add(curr_state)

print("part 1: ", sum(unique_achievable_values))

# part 2 is a graph search. we're trying to find how many nodes [0, 9999] are reachable from the operations
# a directional edge (a, b) if a -[op]-> b by some operation

graph = [[] for _ in range(10000)]

for src in range(len(graph)):
    for operation in possible_operations:
        if 0 <= (dst := operation.eval(src)) < 10000:
            graph[src].append(dst)


def all_reachable_numbers(graph, node):
    discovered = {node}
    stack = [node]
    while stack:
        src = stack.pop()
        for dst in graph[src]:
            if dst not in discovered:
                stack.append(dst)
                discovered.add(dst)
    return discovered


print("part 2: ", sum(all_reachable_numbers(graph, 0)))
