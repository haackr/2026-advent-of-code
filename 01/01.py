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


def getIdCounts(id_list):
    id_count = {}
    for id in id_list:
        id_count[id] = id_count.get(id, 0) + 1
    id_count = dict(sorted(id_count.items(), key=lambda item: item[1], reverse=True))
    return id_count


def threeMostCommon(id_dict):
    id_count = list(id_dict)[:3]
    return id_count


def threeLeastCommon(id_dict):
    id_count = list(id_dict)[-3:]
    return id_count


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
    sample_counts = getIdCounts(parsed_sample)
    most_common_sample_result = multiplyAll(threeMostCommon(sample_counts))
    least_common_sample_result = multiplyAll(threeLeastCommon(sample_counts))
    print(f"Sample Most Common Result: {most_common_sample_result}")
    print(f"Sample Least Common Result: {least_common_sample_result}")

    parsed_input = parseInput(readInputFile("01_input"))
    full_counts = getIdCounts(parsed_input)
    most_common_full_result = multiplyAll(threeMostCommon(full_counts))
    least_common_full_result = multiplyAll(threeLeastCommon(full_counts))
    print(f"Full Most Common Result: {most_common_full_result}")
    print(f"Full Least Common Result: {least_common_full_result}")


if __name__ == "__main__":
    main()
