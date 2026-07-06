import pytest
from string_utils import StringUtils

string_utils = StringUtils()


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    (" skypro", "skypro"),
    ("hello world", "hello world"),
    ("5 сентября", "5 сентября"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected  


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    (" 123abc", "123abc"),
    (" ", ""),
    (" 15 мая", "15 мая"),
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.positive
def test_contains_positive():
    assert string_utils.contains("SkyPro", "S") is True


@pytest. mark.negative
def test_contains_negative():
    assert string_utils.contains("", "sk") is False


@pytest.mark.positive
def test_delete_symbol_positive():
    assert string_utils.delete_symbol("SkyPro", "r") == "SkyPo"


@pytest.mark.negative 
def test_delete_symbol_negative():
    assert string_utils.delete_symbol("", "s") == ""  
