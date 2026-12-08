from itertools import combinations
import numpy as np


def get_distance(a, b):
    delta_x = a[0] - b[0]
    delta_y = a[1] - b[1]
    return delta_x, delta_y, np.sqrt(delta_x**2 + delta_y**2)


def main():
    with open("input.txt", "r") as f_input:
        mat = [list(line.strip()) for line in f_input.readlines()]
        mat_np = np.array(mat) == "#"


    mat_shape = mat_np.shape
    mat_coords = np.argwhere(mat_np).tolist()

    comb_coords = list(combinations(mat_coords, 2))

    print(mat_np)
    print(mat_shape)
    print(mat_coords)

    count = 0
    squares = []

    for coords in comb_coords:
        delta_x, delta_y, dist = get_distance(coords[0], coords[1])
        coord_2 = [coords[1][0] + delta_y, coords[1][1] - delta_x]

        delta_x, delta_y, dist = get_distance(coords[1], coord_2)
        coord_3 = [coord_2[0] + delta_y, coord_2[1] - delta_x]

        square = [
            coords[0],
            coords[1],
            coord_2,
            coord_3,

        ]
        square.sort()

        if (
            coord_2 in mat_coords and
            coord_3 in mat_coords and
            square not in squares
        ):
            squares.append(square)
            count += 1

    print(count)


if __name__ == "__main__":
    main()
