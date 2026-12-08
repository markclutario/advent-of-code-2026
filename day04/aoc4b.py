from collections import Counter


def compare_bcodes(bcode, new_bcode):
    len_code = len(bcode)
    test = [
        1 if (
            bcode[j] == "?" or bcode[j] == new_bcode[j]
        ) else 0
        for j in range(0, len_code)
    ]

    return test


def split_in_chunks(bcode, num):
    return [bcode[i:i+num] for i in range(0, len(bcode), num)]


def main():
    with open("input.txt", "r") as f_input:
        barcodes = [line.strip() for line in f_input.readlines()]

    instruct_count = {}

    for bcode in barcodes:
        if len(set(bcode)) == 1:
            instruct_count[bcode] = 1
        elif len(set(bcode)) == 2 and "?" in bcode:
            instruct_count[bcode] = 1
        elif len(set(bcode)) == len(bcode) and "?" not in bcode:
            instruct_count[bcode] = len(bcode)
        else:
            instruct_count[bcode] = 0
            len_code = len(bcode)
            for i in range(2, len_code+1):
                subcode = bcode[:i]
                len_sub = len(subcode)

                if "?" not in bcode:
                    new_bcode = subcode * (len_code // len_sub) + subcode[:len_code % len_sub]
                    if new_bcode == bcode:
                        instruct_count[bcode] = len_sub
                        break
                    instruct_count[bcode] = len_sub
                else:
                    # mod_bcode = bcode + bcode[:len_code % len_sub]
                    mod_bcode = bcode * 2
                    # print(f"mod_bcode: {mod_bcode} - {len_code}%{len_sub} = {len_code % len_sub}")
                    new_subcode = subcode

                    for j in range(0, len_code, len_sub):
                        sub_mod_bcode = mod_bcode[j:j+len_sub]

                        # print(f"{j}: {len_sub}")
                        if "?" in new_subcode:
                            new_subcode = "".join([sub_mod_bcode[k] if sub_mod_bcode[k] != "?" and new_subcode[k] == "?" else new_subcode[k] for k in range(0, len_sub)])


                    new_bcode = new_subcode * (len_code // len_sub) + new_subcode[:len_code % len_sub]

                    # print(f"{bcode} - {new_bcode} {len_sub}: [{new_subcode}]")
                    result = compare_bcodes(bcode, new_bcode)
                    if sum(result) == len_code:
                        instruct_count[bcode] = len_sub
                        break

                    instruct_count[bcode] = len_sub

            # print(f"bcode: {bcode} - {len(bcode)} - {instruct_count[bcode]}")
            # breakpoint()


    # for key, val in instruct_count.items():
    #     print(f"{val} {key} [{" ".join(split_in_chunks(key, val))}]")

    print(sum(instruct_count.values()))

    breakpoint()


if __name__ == "__main__":
    main()
