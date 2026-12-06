import pytest

from microwave import Fancy_Microwave


@pytest.fixture
def microwave():
    return Fancy_Microwave("[9] [*9] [/2] [1->9] [oct] [bksp]")


def test_initial_state(microwave):
    assert microwave.display_value == "0"
    print(microwave.button_list)
    assert len(microwave.button_list) == 6


def test_num_button_replaces_zero(microwave):
    microwave.button_list["[9]"]()
    assert microwave.display_value == "9"


def test_num_button_appends_right(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[9]"]()
    assert microwave.display_value == "99"


def test_backspace(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[9]"]()
    microwave.button_list["[bksp]"]()
    assert microwave.display_value == "9"
    microwave.button_list["[bksp]"]()
    assert microwave.display_value == "0"
    microwave.button_list["[bksp]"]()
    assert microwave.display_value == "0"


def test_oct(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[oct]"]()
    assert microwave.display_value == "11"


def test_multiply_and_divide(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[*9]"]()
    assert microwave.display_value == "81"
    microwave.button_list["[/2]"]()
    assert microwave.display_value == "40"


def test_replace(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[*9]"]()
    microwave.button_list["[1->9]"]()
    assert microwave.display_value == "89"


def test_clear(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[*9]"]()
    microwave.clear()
    assert microwave.display_value == "0"


def test_cannot_exceed_4_digits(microwave):
    microwave.button_list["[9]"]()
    microwave.button_list["[*9]"]()
    microwave.button_list["[*9]"]()
    microwave.button_list["[*9]"]()
    assert microwave.display_value == "6561"
    result = microwave.button_list["[*9]"]()
    assert result == "BLOCKED"
    assert microwave.display_value == "6561"
