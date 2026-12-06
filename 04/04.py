example_barcodes = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

example_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def check_instruction(instruction, barcode):
    for i in range(len(barcode)):
        if instruction[i % len(instruction)] != barcode[i] and barcode[i] != "?":
            # print("Instruction Invalid")
            return False
    # print("Instruction Valid")
    return True


def find_valid_instruction(barcode):
    instruction = "r"
    inst_length = 0
    while not check_instruction(instruction, barcode):
        inst_length += 1
        instruction = ""
        sub_string = 0
        while len(instruction) < inst_length:
            index = len(instruction) + sub_string * inst_length
            # print(f"Checking index {index} on barcode with {len(barcode)}")
            if index >= len(barcode):
                instruction += "r"
                sub_string = 0
            else:
                check_char = barcode[index]
                # print(f"Checking {check_char}")
                if check_char != "?":
                    instruction += check_char
                    sub_string = 0
                else:
                    sub_string += 1
        # print(f"Found instruction {instruction}")
    print(instruction)
    return instruction


def main():
    with open("input") as file:
        barcodes = file.read()

    examples = example_barcodes.splitlines()
    example_count = 0
    for barcode in examples:
        shortest_instruction = find_valid_instruction(barcode)
        example_count += len(shortest_instruction)
    print(f"Example Sum: {example_count}")

    barcodes_list = barcodes.splitlines()
    solution_count = 0
    for barcode in barcodes_list:
        shortest_instruction = find_valid_instruction(barcode)
        solution_count += len(shortest_instruction)
    print(f"Solution: {solution_count}")

    big_example = find_valid_instruction(example_2.replace("\n", ""))
    print(f"Part Two Example: {len(big_example)}")

    big_solution = find_valid_instruction(barcodes.replace("\n", ""))
    print(f"Part Two Solution: {len(big_solution)}")


if __name__ == "__main__":
    main()
