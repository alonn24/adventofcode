from python.year2026.day_2 import part1, part2


def test_part1_test_case():
    assert part1('obbvb') == 16
    assert part1('roygbv') == 11
    assert part1('vbgyor') == 30
    assert part1('vvvvvv') == 35


def test_part1_real_case():
    with open('inputs/2026/day_2.input.txt') as f:
        testcase = f.read().strip()
    assert part1(testcase) == 3475
