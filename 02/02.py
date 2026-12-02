map = ["r", "o", "y", "g", "b", "v"]


def distanceBetweenStops(a, b, map):
    a_index = map.index(a)
    b_index = map.index(b)
    map_length = len(map)
    distance = (b_index - a_index) % map_length
    if distance == 0:
        distance = map_length
    return distance


def runTrainProgram(program, map):
    total_distance = 0
    last_stop = map[0]
    for inst in program:
        total_distance += distanceBetweenStops(last_stop, inst, map)
        last_stop = inst
    return total_distance


def nextLongestInstruction(current, program, map):
    unique_instructions = list(set(program))
    max_length = 0
    best_inst = ""
    for inst in unique_instructions:
        dist = distanceBetweenStops(current, inst, map)
        if dist > max_length:
            max_length = dist
            best_inst = inst
    return (best_inst, max_length)


def findLongestPath(program, map):
    remaining_program = program
    best_program = []
    last_stop = map[0]
    total_distance = 0
    for i in range(len(program)):
        next_inst, next_dist = nextLongestInstruction(last_stop, remaining_program, map)
        total_distance += next_dist
        best_program.append(next_inst)
        remaining_program.remove(next_inst)
        last_stop = next_inst
    return total_distance


def main():
    with open("02_input") as file:
        program = list(file.read().strip())
    print(runTrainProgram(program, map))
    print(findLongestPath(program, map))


if __name__ == "__main__":
    main()
