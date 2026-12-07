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


def find_center_light(distances):
    # print(light_distances)
    summed_distances = {}
    for light in distances:
        summed_distances[light] = sum(distances[light].values())
    # print(summed_distances)
    return min(summed_distances, key=summed_distances.get)


def map_all_distances(lights):
    return {light: map_light_distances(light, lights) for light in lights}


def map_light_distances(a, lights):
    distances = {a: 0}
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


def find_light_coordinate(light_id, known_lights, known_distances):
    light_1 = next(iter(known_lights))
    # print(light_1)
    check_coordinates = find_all_in_radius(
        known_lights[light_1], known_distances[light_1][light_id]
    )
    # print(check_coordinates)
    solutions = set()
    for x, y in check_coordinates:
        if all(
            abs(x - kx) + abs(y - ky) == known_distances[k][light_id]
            for k, (kx, ky) in known_lights.items()
        ):
            solutions.add((x, y))
    return solutions


def find_all_in_radius(coordinate, distance):
    all_coordinates = set()
    x, y = coordinate
    for dx in range(-distance, distance + 1):
        dy = distance - abs(dx)
        all_coordinates.add((x + dx, y + dy))
        all_coordinates.add((x + dx, y - dy))
    return all_coordinates


def map_all_coords(lights, known_lights, known_distances):
    while len(known_lights) < len(lights):
        for light_id in lights:
            if light_id in known_lights:
                continue
            coords = find_light_coordinate(light_id, known_lights, known_distances)
            if len(coords) == 1:
                known_lights[light_id] = next(iter(coords))
    return known_lights


def main():
    example_lights = parse_lights(example_1)
    # print(example_lights)
    example_distances = map_all_distances(example_lights)
    print(f"Example 1 Solution: {find_center_light(example_distances)}")

    with open("input") as input_file:
        runway_lights = parse_lights(input_file.read().strip())

    known_distances = map_all_distances(runway_lights)

    print(f"Part 1 Solution: {find_center_light(known_distances)}")

    known_lights = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    known_lights = map_all_coords(runway_lights, known_lights, known_distances)

    print(f"Coordinate for 2026: {known_lights["2026"]}")


if __name__ == "__main__":
    main()
