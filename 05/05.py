from itertools import product

from microwave import Fancy_Microwave

example_button_string = "[9] [*9] [/2] [1->9] [oct] [bksp]"
full_button_string = "[6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]"


def find_all_possible_times(microwave, max_presses=3):
    results = set()
    results.add(0)
    buttons = list(microwave.button_list.keys())
    for presses in range(1, max_presses + 1):
        for sequence in product(buttons, repeat=presses):
            microwave.clear()
            print(sequence)
            for button in sequence:
                microwave.button_list[button]()
            results.add(int(microwave.display_value))
    return results


def find_more_possible_times(microwave):
    results = set({0})
    new_results = set({0})
    buttons = list(microwave.button_list.keys())
    while len(new_results) > 0:
        init_value = next(iter(new_results))
        new_results.remove(init_value)
        print(f"Testing init value: {init_value}")
        for button in buttons:
            microwave.set_display_value(init_value)
            result = microwave.button_list[button]()
            print(f"{init_value} {button}: {result}")
            if result != "BLOCKED" and int(result) not in results:
                new_results.add(int(result))
                results.add(int(result))
    return results


def main():
    example_microwave = Fancy_Microwave(example_button_string)
    print(f"Example Sum: {sum(find_all_possible_times(example_microwave))}")

    solution_1_microwave = Fancy_Microwave(full_button_string)
    print(f"Part 1 Solution: {sum(find_all_possible_times(solution_1_microwave))}")

    print(f"Example Sum Part 2: {sum(find_more_possible_times(example_microwave))}")

    print(f"Part 2 Solution: {sum(find_more_possible_times(solution_1_microwave))}")


if __name__ == "__main__":
    main()
