from itertools import combinations
import numpy as np
import math


def main():
    with open("input.txt", "r") as f_input:
        mat = [list(line.strip()) for line in f_input.readlines()]
        mat_np = np.array(mat) == "#"

    mat_coords = np.argwhere(mat_np)

    comb_count = math.comb(len(mat_coords), 4)

    breakpoint()

    comb_coords = combinations(mat_coords, 4)

    count = 0
    coord_count = 0
    for coords in comb_coords:
        a, b, c, d = coords
        dist = [
            (a[0] - b[0])**2 + (a[1] - b[1])**2,
            (a[0] - c[0])**2 + (a[1] - c[1])**2,
            (a[0] - d[0])**2 + (a[1] - d[1])**2,
            (b[0] - c[0])**2 + (b[1] - c[1])**2,
            (b[0] - d[0])**2 + (b[1] - d[1])**2,
            (c[0] - d[0])**2 + (c[1] - d[1])**2,
        ]

        dist.sort()

        dx = np.abs(a[0] - b[0])
        dy = np.abs(a[1] - b[1])

        is_zero_dist = 0 not in dist
        is_equal_side = np.unique(dist[0:4]).size == 1
        is_equal_diag = np.unique(dist[4:]).size == 1
        not_rotated = dx == 0 or dy == 0

        if is_zero_dist and is_equal_side and is_equal_diag and not_rotated:
            count += 1

            # print(coords)
            # print(dist)
            # print([dx, dy])
            # print()

        print([count, coord_count])
        coord_count += 1

    print(count)

    # import code
    # code.interact(local=dict(globals(), **locals()))


if __name__ == "__main__":
    main()
