from python.year2026.day_1 import part1, part2

testcase = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''


def test_day1_part1_test_case():
    assert part1(testcase) == 186276


def test_day1_part1_real_case():
    with open('inputs/2026/day_1.input.txt', 'r') as f:
        realcase = f.read()
    assert part1(realcase) == 30132480


def test_day1_part2_test_case():
    assert part2(testcase) == 193050


def test_day1_part2_real_case():
    with open('inputs/2026/day_1.input.txt', 'r') as f:
        realcase = f.read()
    assert part2(realcase) == 13971330
