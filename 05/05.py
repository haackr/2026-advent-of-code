import math
import re

example_button_string = "[9] [*9] [/2] [1->9] [oct] [bksp]"
full_button_string = "[6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]"


class Fancy_Microwave:

    def __init__(self, button_list_string):
        self.display_value = "0"
        self.button_list = self.parse_button_list_string(button_list_string)

    def parse_button_list_string(self, button_list_string):
        button_strings = button_list_string.split(" ")
        button_list = {}
        for button in button_strings:
            if button == "[bksp]":
                button_list[button] = lambda: self.backspace()
            elif button == "[oct]":
                button_list[button] = lambda: self.oct()
            elif n := re.fullmatch(r"\[(\d+)\]", button):
                num = n.group(1)
                button_list[button] = lambda n=num: self.num_press(n)
            elif n := re.fullmatch(r"\[\*(\d+)\]", button):
                num = n.group(1)
                button_list[button] = lambda n=num: self.multiply(n)
            elif n := re.fullmatch(r"\[\\(\d+)\]", button):
                num = n.group(1)
                button_list[button] = lambda n=num: self.divide(n)
            elif n := re.fullmatch(r"\[(\d+)->(\d+)\]", button):
                a, b = n.group(1), n.group(2)
                button_list[button] = lambda x=a, y=b: self.replace(x, y)
        return button_list

    def num_press(self, num):
        if isinstance(num, int):
            num = str(num)
        if self.display_value == "0":
            self.display_value = num
        else:
            self.display_value += num
        return self.display_value

    def multiply(self, num):
        if isinstance(num, str):
            num = int(num)
        self.display_value = str(int(self.display_value) * num)
        return self.display_value

    def divide(self, num):
        if isinstance(num, str):
            num = int(num)
        self.display_value = str(math.floor(int(self.display_value) / num))
        return self.display_value

    def replace(self, a, b):
        if isinstance(a, int):
            a = str(a)
        if isinstance(b, int):
            b = str(b)
        self.display_value = self.display_value.replace(a, b)
        return self.display_value

    def oct(self):
        self.display_value = oct(int(self.display_value)).replace("0o", "")

    def backspace(self):
        self.display_value = self.display_value[:-1]
        if len(self.display_value) == 0:
            self.display_value = "0"
