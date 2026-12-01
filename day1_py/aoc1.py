from collections import Counter

def main():

    with open("aoc1_input.txt", "r") as f_input:
        ids = [int(id_txt.strip()) for id_txt in f_input.readlines()]

    most_common = Counter(ids).most_common(3)
    least_common = Counter(ids).most_common()[-3:]

    most_common_product = most_common[0][0] * most_common[1][0] * most_common[2][0]
    least_common_product = least_common[0][0] * least_common[1][0] * least_common[2][0]

    print(most_common_product)
    print(least_common_product)

    breakpoint()


if __name__ == "__main__":
    main()
