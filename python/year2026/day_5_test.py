from python.year2026.day_5 import calc, part1, part2


def test_calc():
    # assert calc('9', 'oct', '/2') == 5
    assert calc(9, 'oct') == 11
    assert calc(11, '/2') == 5

    assert calc(0, '9') == 9
    assert calc(9, '9') == 99

    assert calc(0, '*9') == 0
    assert calc(9, '*9') == 81

    assert calc(0, '/3') == 0
    assert calc(9, '/3') == 3
    assert calc(9, '/8') == 1

    assert calc(123, '1->8') == 823
    assert calc(121, '1->8') == 828
    assert calc(121, '7->8') == 121

    assert calc(0, 'oct') == 0
    assert calc(123, 'oct') == 173
    assert calc(173, 'oct') == 255

    assert calc(0, 'bksp') == 0
    assert calc(3, 'bksp') == 0
    assert calc(173, 'bksp') == 17


def test_part1_test_case():
    assert part1("[9] [*9] [/2] [1->9] [oct] [bksp]") == 4268


def test_part1_real_case():
    # 20168 too low
    assert part1("[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]") == 21665


def test_part2_test_case():
    assert part2("[9] [*9] [/2] [1->9] [oct] [bksp]") == 35332647


def test_part2_real_case():
    # 38373223 too low
    assert part2("[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]") == 40020712
