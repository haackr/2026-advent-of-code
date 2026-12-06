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


def main():
    example_microwave = Fancy_Microwave(example_button_string)
    print(f"Example Sum: {sum(find_all_possible_times(example_microwave))}")

    solution_1_microwave = Fancy_Microwave(full_button_string)
    print(f"Part 1 Solution: {sum(find_all_possible_times(solution_1_microwave))}")


if __name__ == "__main__":
    main()
