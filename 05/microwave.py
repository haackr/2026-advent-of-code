import math
import re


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
            elif n := re.fullmatch(r"\[/(\d+)\]", button):
                num = n.group(1)
                button_list[button] = lambda n=num: self.divide(n)
            elif n := re.fullmatch(r"\[(\d+)->(\d+)\]", button):
                a, b = n.group(1), n.group(2)
                button_list[button] = lambda x=a, y=b: self.replace(x, y)
        return button_list

    def set_display_value(self, num):
        if isinstance(num, int):
            num = str(num)
        if len(num) > 4:
            return "BLOCKED"
        self.display_value = num
        if self.display_value == "":
            self.display_value = "0"
        return self.display_value

    def num_press(self, num):
        if isinstance(num, int):
            num = str(num)
        if self.display_value == "0":
            return self.set_display_value(num)
        else:
            return self.set_display_value(self.display_value + num)

    def multiply(self, num):
        if isinstance(num, str):
            num = int(num)
        return self.set_display_value(str(int(self.display_value) * num))

    def divide(self, num):
        if isinstance(num, str):
            num = int(num)
        if self.display_value == "0":
            return self.display_value
        return self.set_display_value(str(math.floor(int(self.display_value) / num)))

    def replace(self, a, b):
        if isinstance(a, int):
            a = str(a)
        if isinstance(b, int):
            b = str(b)
        return self.set_display_value(self.display_value.replace(a, b))

    def oct(self):
        return self.set_display_value(oct(int(self.display_value)).replace("0o", ""))

    def backspace(self):
        return self.set_display_value(self.display_value[:-1])
        if len(self.display_value) == 0:
            self.display_value = "0"
        return self.display_value

    def clear(self):
        self.display_value = "0"
