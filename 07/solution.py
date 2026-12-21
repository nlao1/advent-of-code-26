from dataclasses import dataclass
import re
from ortools.linear_solver import pywraplp
from typing import Any

# FILE = open("example.txt")
FILE = open("input.txt")


@dataclass
class Basic:
    node: str


@dataclass(kw_only=True)
class Delta(Basic):
    x: int
    y: int
    target: str


@dataclass(kw_only=True)
class At(Basic):
    x: int
    y: int


@dataclass(kw_only=True)
class Between(Basic):
    limit1: str
    limit2: str


Info = Delta | At | Between


def parse_info_line(info_line) -> Info | None:
    at_pattern = r"([A-Z]+) is at (\d+),(\d+)"
    delta_pattern = r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)"
    between_pattern = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"
    if m := re.match(at_pattern, info_line):
        node = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        return At(node, x=x, y=y)

    if m := re.match(delta_pattern, info_line):
        node = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        target = m.group(4)
        return Delta(node, x=x, y=y, target=target)

    if m := re.match(between_pattern, info_line):
        node = m.group(1)
        limit1 = m.group(2)
        limit2 = m.group(3)
        return Between(node, limit1=limit1, limit2=limit2)
    return None


lines = FILE.readlines()

# pyrefly: ignore[bad-assignment]
infos: list[Info] = [parse_info_line(l) for l in lines]


known_locations = {}


def solve_info(known_locations, info) -> None | tuple[str, int, int]:
    match info:
        case At(node=node, x=x, y=y):
            return node, x, y
        case Between(node=node, limit1=limit1, limit2=limit2):
            if limit1 in known_locations and limit2 in known_locations:

                limit1_x, limit1_y = known_locations[limit1]
                limit2_x, limit2_y = known_locations[limit2]
                return (
                    node,
                    ((limit1_x + limit2_x) // 2),
                    ((limit1_y + limit2_y) // 2),
                )

            if node in known_locations and limit2 in known_locations:
                node_x, node_y = known_locations[node]
                limit2_x, limit2_y = known_locations[limit2]
                dx = limit2_x - node_x
                dy = limit2_y - node_y
                return (
                    limit1,
                    node_x - dx,
                    node_y - dy,
                )
            if node in known_locations and limit1 in known_locations:
                node_x, node_y = known_locations[node]
                limit1_x, limit1_y = known_locations[limit1]
                dx = limit1_x - node_x
                dy = limit1_y - node_y
                return (node, node_x + dx, node_y + dy)

        case Delta(node=node, x=x, y=y, target=target):
            if target in known_locations:
                target_x, target_y = known_locations[target]
                return node, target_x + x, target_y + y
            elif node in known_locations:
                node_x, node_y = known_locations[node]
                return target, node_x - x, node_x - y

    return None


while "SHOVEL" not in known_locations:
    for info in infos:
        if solution := solve_info(known_locations, info):
            node, x, y = solution
            known_locations[node] = (x, y)

print(known_locations["SHOVEL"])

# I have read that part 2 must be done with a constraint solver, which is kind
# of annoying. But alas, that's why we have ortools

solver = pywraplp.Solver.CreateSolver("GLOP")
solver_vars: dict[str, tuple[Any, Any]] = {}


def get_solver_vars(s: str) -> tuple[Any, Any]:
    infinity = solver.infinity()
    if s not in solver_vars:
        s_x = solver.IntVar(-infinity, infinity, f"{s}_x")
        s_y = solver.IntVar(-infinity, infinity, f"{s}_y")
        solver_vars[s] = (s_x, s_y)
    return solver_vars[s]


def add_constraint_to_solver(info: Info) -> None:
    match info:
        case At(node=node, x=x, y=y):
            node_x, node_y = get_solver_vars(node)
            solver.Add(node_x == x)
            solver.Add(node_y == y)
        case Delta(node=node, x=x, y=y, target=target):
            node_x, node_y = get_solver_vars(node)
            target_x, target_y = get_solver_vars(target)
            solver.Add(node_x == target_x + x)
            solver.Add(node_y == target_y + y)
        case Between(node=node, limit1=limit1, limit2=limit2):
            node_x, node_y = get_solver_vars(node)
            limit1_x, limit1_y = get_solver_vars(limit1)
            limit2_x, limit2_y = get_solver_vars(limit2)
            solver.Add(2 * node_x == (limit1_x + limit2_x))
            solver.Add(2 * node_y == (limit1_y + limit2_y))


for info in infos:
    add_constraint_to_solver(info)

X_x, X_y = solver_vars["X"]
# dummy objective; i didn't know you could do that but that makes sense
solver.Minimize(0)
if solver.Solve() == pywraplp.Solver.OPTIMAL:
    print(f"({X_x.solution_value()},{X_y.solution_value()})")
