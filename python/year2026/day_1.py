from collections import defaultdict


def get_sorted(numbers: list[int]):
    # Add all numbers to map with default 0
    map: defaultdict[int, int] = defaultdict(int)
    for x in numbers:
        map[x] += 1
    # sort the map
    return sorted(map.items(), key=lambda x: x[1], reverse=True)


def part1(testcase: str):
    # Find all numbers by split line
    numbers = [int(x) for x in testcase.splitlines()]
    sorted_map = get_sorted(numbers)
    # Get first 3 numbers and multiply them
    [first, second, third] = sorted_map[:3]
    return first[0] * second[0] * third[0]


def part2(testcase: str):
    # Find all numbers by split line
    numbers = [int(x) for x in testcase.splitlines()]
    sorted_map = get_sorted(numbers)
    # Get first 3 numbers and multiply them
    [first, second, third] = sorted_map[-3:]
    return first[0] * second[0] * third[0]
