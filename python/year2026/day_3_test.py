from python.year2026.day_3 import part1, part2


def test_part1_test_case():
    testcase = '''#...#
.....
.....
.....
#...#'''
    assert part1(testcase) == 1

    testcase = '''#.#.#
.....
#.#.#
.....
#.#.#'''
    assert part1(testcase) == 5

    testcase = '''#####
#####
#####
#####
#####'''
    assert part1(testcase) == 30


def test_part1_real_case():
    with open('inputs/2026/day_3.input.txt') as f:
        testcase = f.read().strip()
    assert part1(testcase) == 387


def test_part2_test_case():
    testcase = '''#..#..#
.......
.......
#..#..#
.......
.......
#..#..#'''
    assert part2(testcase) == 6


def test_part2_real_case():
    with open('inputs/2026/day_3.input.txt') as f:
        testcase = f.read().strip()
        # 563 Too low
    assert part2(testcase) == 1916
