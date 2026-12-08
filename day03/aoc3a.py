from itertools import combinations
import numpy as np
import math


def get_distance(a, b):
    return np.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)


def main():
    with open("sample3.txt", "r") as f_input:
        mat = [list(line.strip()) for line in f_input.readlines()]
        mat_np = np.array(mat) == "#"


    mat_shape = mat_np.shape
    mat_coords = np.argwhere(mat_np).tolist()

    print(mat_np)
    print(mat_shape)

    count = 0
    squares = []

    for coord in mat_coords:
        for dist in range(1, mat_shape[0]):
            square = [
                coord,
                [coord[0], coord[1] + dist],
                [coord[0] + dist, coord[1]],
                [coord[0] + dist, coord[1] + dist],
            ]


            if (
                square[1] in mat_coords and
                square[2] in mat_coords and
                square[3] in mat_coords and
                square not in squares
            ):
                squares.append(square)
                count += 1

            rot_square = [
                coord,
                [coord[0] - dist, coord[1] + dist],
                [coord[0] + dist, coord[1] + dist],
                [coord[0], coord[1] + dist * 2],
            ]

            if (
                rot_square[1] in mat_coords and
                rot_square[2] in mat_coords and
                rot_square[3] in mat_coords and
                rot_square not in squares
            ):
                squares.append(rot_square)
                count += 1


    print(count)

    breakpoint()


if __name__ == "__main__":
    main()
