from collections import defaultdict

example_1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def parse_lights(string):
    light_strings = string.strip().splitlines()
    lights = defaultdict(set)
    for light_string in light_strings:
        id, connection_strings = light_string.split("-")
        connections = connection_strings.split(",")
        for connection in connections:
            lights[id].add(connection)
            lights[connection].add(id)
    return lights


def find_center_light(lights):
    light_distances = {}
    for light in lights:

        # This isn't very effeceient as I'm doing BFS for every distance twice
        distances = map_light_distances(light, lights)
        light_distances[light] = distances
    # print(light_distances)
    summed_distances = {}
    for light in light_distances:
        summed_distances[light] = sum(light_distances[light].values())
    # print(summed_distances)
    return min(summed_distances, key=summed_distances.get)


def map_light_distances(a, lights):
    distances = {}
    next_round = lights[a]
    # print(next)
    current_distance = 1
    while len(next_round) > 0:
        current_round = next_round
        # print(f"Current Round: {current_round}")
        next_round = set({})
        for light in current_round:
            # print(f"Checking {light}")
            if light != a:
                distances[light] = current_distance
            for next_light in lights[light]:
                # print(next_light)
                if next_light not in distances:
                    next_round.add(next_light)
        current_distance += 1
    return distances


def main():
    example_lights = parse_lights(example_1)
    # print(example_lights)
    print(f"Example 1 Solution: {find_center_light(example_lights)}")

    with open("input") as input_file:
        runway_lights = parse_lights(input_file.read().strip())

    print(f"Part 1 Solution: {find_center_light(runway_lights)}")


if __name__ == "__main__":
    main()
