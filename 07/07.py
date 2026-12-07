import enum
import re
from collections import deque

import numpy as np

example_instructions = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def build_map(instructions):
    map, remaining_instructions = find_known_points(instructions)
    # print(map)
    # print(f"{len(map)} points found {len(remaining_instructions)} remaining")
    map = find_unknown_points(remaining_instructions, map)
    return map


def find_known_points(instructions):
    map = {}
    remaining_instructions = []
    for instruction in instructions:
        if inst := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", instruction):
            key = inst.group(1)
            x, y = int(inst.group(2)), int(inst.group(3))
            map[key] = (x, y)
        else:
            remaining_instructions.append(instruction)
    return map, remaining_instructions


def find_unknown_points(instructions, map):
    unfound_points = deque(instructions)
    previous_count = len(map)
    while len(unfound_points) > 0 and "SHOVEL" not in map:
        # print(f"{len(map)} known points, {len(unfound_points)} to go")
        instruction = unfound_points.popleft()
        if inst := re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", instruction
        ):
            key = inst.group(1)
            dx, dy = int(inst.group(2)), int(inst.group(3))
            b = inst.group(4)
            # print(f"{key} {dx}, {dy} from {b}")
            if b in map:
                bx, by = map[b]
                # print(f"{b} at {bx}, {by}")
                x, y = bx + dx, by + dy
                # print(f"new x {bx} + {dx} = {x} | new y {by} + {dy} = {y}")
                map[key] = (x, y)
            elif key in map:
                x, y = map[key]
                bx, by = x - dx, y - dy
                map[b] = (bx, by)
            else:
                unfound_points.append(instruction)
        elif inst := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction
        ):
            key = inst.group(1)
            a, b = inst.group(2), inst.group(3)
            if a in map and b in map:
                ax, ay = map[a]
                bx, by = map[b]
                x = (ax + bx) // 2
                y = (ay + by) // 2
                map[key] = (x, y)
            elif a in map and key in map:
                ax, ay = map[a]
                x, y = map[key]
                bx = 2 * x - ax
                by = 2 * y - ay
                map[b] = (bx, by)
            elif b in map and key in map:
                bx, by = map[b]
                x, y = map[key]
                ax = 2 * x - bx
                ay = 2 * y - by
                map[a] = (ax, ay)
            else:
                unfound_points.append(instruction)
        else:
            print("BAD INSTRUCTION")
            unfound_points.append(instruction)
            break
    return map


def solve_map_linalg(instructions):
    points = set()
    parsed_instructions = []

    for instruction in instructions:
        if inst := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", instruction):
            key = inst.group(1)
            x, y = int(inst.group(2)), int(inst.group(3))
            parsed_instructions.append(({key: 1}, x, y))
            points.add(key)
        elif inst := re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", instruction
        ):
            a, b = inst.group(1), inst.group(4)
            dx, dy = int(inst.group(2)), int(inst.group(3))
            parsed_instructions.append(({a: 1, b: -1}, dx, dy))
            points.update([a, b])
        elif inst := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction
        ):
            mid, a, b = inst.group(1), inst.group(2), inst.group(3)
            parsed_instructions.append(({mid: 2, a: -1, b: -1}, 0, 0))
            points.update([mid, a, b])

    cols = sorted(points)
    idx = {name: i for i, name in enumerate(cols)}

    A = np.zeros((len(parsed_instructions), len(cols)), dtype=float)
    B = np.zeros((len(parsed_instructions), 2), dtype=float)

    for i, (coeffs, x, y) in enumerate(parsed_instructions):
        for name, val in coeffs.items():
            A[i, idx[name]] = val
            B[i] = [x, y]

    coords, _, _, _ = np.linalg.lstsq(A, B, rcond=None)

    return {
        name: (round(coords[i, 0]), round(coords[i, 1])) for i, name in enumerate(cols)
    }


def main():
    examples = example_instructions.strip().splitlines()
    example_map = build_map(examples)
    print(f"Example Solution: {example_map["SHOVEL"]}")
    with open("input") as input_file:
        instructions = input_file.read().splitlines()
    solution_map = build_map(instructions)
    print(f"Part 1 Solution: {solution_map["SHOVEL"]}")
    new_solution_map = solve_map_linalg(instructions)
    print(f"Part 1 Check: {new_solution_map["SHOVEL"]}")
    print(f"Part 2 Solution: {new_solution_map["X"]}")


if __name__ == "__main__":
    main()
