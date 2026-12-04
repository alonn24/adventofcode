colors = list('roygbv')
colors_len = len(colors)
indices = {c: i for i, c in enumerate(colors)}


def next_color(c: str) -> str:
    return colors[(indices[c] + 1) % colors_len]


def count_to_next_color(current: str, target: str) -> int:
    count = 1
    current = next_color(current)
    while current != target:
        current = next_color(current)
        count += 1
    return count


def part1(testcase: str):
    instructions = list(testcase)
    current = 'r'
    steps = 0
    for instruction in instructions:
        steps += count_to_next_color(current, instruction)
        current = instruction
    return steps


def part2(testcase: str):
    # Sort by index by distance from r in reverse
    sorted_instructions = sorted(testcase, key=lambda c: count_to_next_color('r', c), reverse=True)
    return part1(''.join(sorted_instructions))
