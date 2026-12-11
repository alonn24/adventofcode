from python.year2026.day_4 import get_match, get_row_min_instructions, part1, part2


def test_get_match():
    assert get_match("?", "?") == "?"
    assert get_match("?", "a") == "a"
    assert get_match("a", "?") == "a"
    assert get_match("rgb", "rgb") == "rgb"
    assert get_match("a", "b") is None


def test_get_row_min_instructions_test_case():
    assert get_row_min_instructions("rgbrgbrgbr") == 3
    assert get_row_min_instructions("?rv") == 2
    assert get_row_min_instructions("o??v???y") == 5
    assert get_row_min_instructions("??bg?v??") == 4
    assert get_row_min_instructions("??b?????") == 1


def test_part1_test_case():
    testcase = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''
    assert part1(testcase) == 3 + 2 + 5 + 4 + 1 + 1


def test_part1_real_case():
    with open('inputs/2026/day_4.input.txt') as f:
        testcase = f.read().strip()
        # 563 Too low
        assert part1(testcase) == 7924


def test_part2_test_case():
    testcase = '''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r'''
    assert part2(testcase) == 16


def test_part2_real_case():
    with open('inputs/2026/day_4.input.txt') as f:
        testcase = f.read().strip()
        # 563 Too low
        assert part2(testcase) == 1872
