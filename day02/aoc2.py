from collections import Counter

def main():
    base = "roygbv"
    base_idx = {key: idx for idx, key in enumerate(list(base))}

    with open("program2.txt", "r") as f_input:
        program = list(f_input.readlines()[0].strip())

    program_counter = Counter(program)

    new_base = "rvbgyo"

    new_program = ""

    for pos in list(new_base):
        if pos in program:
            new_program = new_program + (pos * program_counter[pos])


    dist = 0
    prev_pos = "r"
    prev_pos_dist = base_idx[prev_pos]
    for curr_pos in new_program:
        curr_pos_dist = base_idx[curr_pos]
        dist_segment = curr_pos_dist - prev_pos_dist

        if base_idx[curr_pos] <= base_idx[prev_pos]:
            dist_segment += len(base)

        dist += dist_segment

        print(f"{curr_pos} {prev_pos} - {dist_segment} = {curr_pos_dist} {prev_pos_dist}")

        prev_pos = curr_pos
        prev_pos_dist = curr_pos_dist

    print(f"total distance: {dist}")

if __name__ == "__main__":
    main()
