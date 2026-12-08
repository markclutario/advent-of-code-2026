import pprint


def compare_barcodes(orig, subcode):
    is_same = [
        1 if orig[i] == subcode[i] or orig[i] == "?"
        else 0 for i in range(0, len(orig))
    ]

    return sum(is_same) == len(orig)


def main():
    with open("input.txt", "r") as f_input:
        barcodes = [line.strip() for line in f_input.readlines()]

    # barcodes = ["".join(barcodes)]

    instruct_count = []

    for bcode in barcodes:
        print(f"barcode string: {bcode}")
        if len(set(bcode)) == 1:
            key = bcode[0]
            if key == "?":
                key = "r"
            instruct_count.append({"count": 1, "key": key})
        elif len(set(bcode)) == 2 and "?" in bcode:
            key = list(set(bcode) - set("?"))[0]
            instruct_count.append({"count": 1, "key": key})
        elif len(set(bcode)) == len(bcode) and "?" not in bcode:
            instruct_count.append({"count": len(bcode), "key": bcode})
        else:
            len_bcode = len(bcode)

            subcode = ""
            for i in range(0, len_bcode):
                subcode = subcode + bcode[i]
                subcode_backup = subcode
                len_sub = len(subcode)

                count = 1
                for j in range(0, len_bcode, len_sub):
                    orig = bcode[0:j+len_sub]
                    orig_sub = bcode[j:j+len_sub]

                    if i > 0:
                        for idx, k in enumerate(subcode):
                            if k == "?" and idx < len(orig_sub): 
                                subcode = subcode[:idx] + orig_sub[idx] + subcode[idx + 1:]

                    mod_subcode = subcode * count
                    if len(mod_subcode) > len(orig):
                        mod_subcode = mod_subcode[:len(orig)]

                    if j > 0 and not compare_barcodes(orig, mod_subcode):
                        subcode = subcode_backup
                        break

                    count += 1

                if max(range(0, len_bcode, len_sub)) == j and compare_barcodes(orig, mod_subcode):
                    instruct_count.append({"count": len_sub, "key": subcode})
                    break

    pprint.pp(instruct_count, indent=2)
    steps = 0
    for val1 in instruct_count:
        steps += val1["count"]

    print(steps)

if __name__ == "__main__":
    main()
