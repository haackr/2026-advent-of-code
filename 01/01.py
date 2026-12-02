sample_data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def threeMostCommon(id_list):
    id_count = {}
    for id in id_list:
        id_count[id] = id_count.get(id, 0) + 1
    id_count = dict(sorted(id_count.items(), key=lambda item: item[1], reverse=True))
    return list(id_count)[:3]


def multiplyAll(nums):
    result = 1
    for num in nums:
        result *= num
    return result


def parseInput(input_string):
    input_list = input_string.splitlines()
    input_list = [int(x) for x in input_list]
    return input_list


def readInputFile(file):
    with open(file, "r", encoding="utf-8") as file:
        input_string = file.read()
    return input_string


def main():
    parsed_sample = parseInput(sample_data)
    sample_result = multiplyAll(threeMostCommon(parsed_sample))
    print(f"Sample result: {sample_result}")

    parsed_input = parseInput(readInputFile("01_input"))
    input_result = multiplyAll(threeMostCommon(parsed_input))
    print(f"Full Result: {input_result}")


if __name__ == "__main__":
    main()
