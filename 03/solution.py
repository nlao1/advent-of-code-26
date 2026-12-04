import sys

D = [l.strip() for l in sys.stdin.readlines() if l]

H = len(D)
W = len(D[0])

count = 0
for i in range(H):
    for j in range(W):
        for k in range(1, min(W - j, H - i)):
            if (
                D[i + k][j + k] == "#"
                and D[i][j + k] == "#"
                and D[i][j] == "#"
                and D[i + k][j] == "#"
            ):
                count += 1

print(count)

tree_positions: set[tuple[int, int]] = set(
    (i, j) for i in range(H) for j in range(W) if D[i][j] == "#"
)

count2 = 0


def in_bounds(row, col, *, H, W):
    return row >= 0 and col >= 0 and row < H and col < W


for i, j in tree_positions:
    if D[i][j] != "#":
        continue
    for tree_row, tree_col in tree_positions:
        # skip the current tree cell
        if tree_row == i and tree_col == j:
            continue
        # only scan up and to the right. we go from [0, pi/2)
        if tree_row > i or tree_col <= j:
            continue
        diff_height = abs(i - tree_row)
        diff_width = abs(tree_col - j)
        # tricky geometry
        v3 = (i + diff_width, j + diff_height)
        v4 = (i - diff_height + diff_width, j + diff_width + diff_height)
        if (
            in_bounds(*v3, H=H, W=W)
            and D[v3[0]][v3[1]] == "#"
            and in_bounds(*v4, H=H, W=W)
            and D[v4[0]][v4[1]] == "#"
        ):

            count2 += 1

print(count2)
