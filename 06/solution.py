import sys
from collections import defaultdict, deque

graph = defaultdict(set)

# FILE = sys.stdin
FILE = open("input.txt")
src_to_dest = [l.strip().split("-") for l in FILE.readlines() if l]

for src_str, dests_str in src_to_dest:
    src = int(src_str)
    for dest_str in dests_str.split(","):
        dest = int(dest_str)
        graph[src].add(dest)
        graph[dest].add(src)

# middle = furthest distance from the corner
deg_2_nodes = []
for u, neighbors in graph.items():
    if len(neighbors) == 2:
        deg_2_nodes.append(u)


def bfs(graph, starts: list[int]) -> dict[int, int]:
    discovered = set(starts)
    q = deque(starts)
    distances_from_start = defaultdict(int)

    while len(q) > 0:
        node = q.popleft()
        for neighbor in graph[node]:
            if neighbor not in discovered:
                discovered.add(neighbor)
                q.append(neighbor)
                distances_from_start[neighbor] = distances_from_start[node] + 1

    return distances_from_start


distances_from_start = bfs(graph, deg_2_nodes)
print(
    "part 1: ", max(distances_from_start.keys(), key=lambda x: distances_from_start[x])
)

target_node = 1491
known_coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def find_possible_positions(known_coordinates: dict[int, tuple[int, int]], target):

    solutions = []
    # iterate through the "circle" around a known coordinate and the target via
    # "trilateration"

    distances_from_target: dict[int, int] = bfs(graph, [target])

    # we need to arbitrarily choose one for the below process
    helper_id = 1
    helper_r, helper_c = known_coordinates[helper_id]
    dist_helper_target = distances_from_target[helper_id]
    for diff_row in range(-dist_helper_target, dist_helper_target + 1):
        diff_col = dist_helper_target - abs(diff_row)

        for dc in [-diff_col, diff_col]:
            r = helper_r + diff_row
            c = helper_c + dc

            if all(
                abs(r - r_other) + abs(c - c_other) == distances_from_target[id]
                for id, (r_other, c_other) in known_coordinates.items()
            ):
                solutions.append((r, c))
    return solutions


corners = [1491, 1499, 51, 1280]
for corner in corners:
    print(
        f"possible locations of {corner}",
        find_possible_positions(known_coordinates, corner),
    )

# the side length is 40, so do some manual processing of the print out
"""
1491 ------- 1499
|              |
|              |
|              |
|              |
1280 -------  51
"""
# the only solution:
# 1280: (60, 66), 51: (60, 26), 1499: (20, 26), 1491: (20, 66)

known_coordinates[1280] = (60, 66)
known_coordinates[51] = (60, 26)
known_coordinates[1499] = (20, 26)
known_coordinates[1491] = (20, 66)

print("answer: ", find_possible_positions(known_coordinates, 2026))
