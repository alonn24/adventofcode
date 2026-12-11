import re


def get_match(a: str, b: str):
    res = [x for x in a]
    for x in range(min(len(a), len(b))):
        if a[x] == b[x]:  # both ? and chars
            res[x] = a[x]
        elif a[x] == '?':
            res[x] = b[x]
        elif b[x] == '?':
            res[x] = a[x]
        else:
            return None
    return "".join(res)


def get_row_min_instructions(testcase: str):
    if all(x == '?' for x in testcase):
        return 1

    for x in range(1, len(testcase)):
        # try to match n at a time, 1,2,3, etc
        candidate = testcase[:x]
        # Start with the first
        pattern: str | None = candidate
        for i in range(x, len(testcase), x):
            pattern = get_match(pattern, testcase[i:i + x])
            if pattern is None:
                break

        if pattern is not None:
            return len(pattern)
    return len(testcase)


def part1(testcase: str):
    minimums = [get_row_min_instructions(x) for x in testcase.splitlines()]
    return sum(minimums)


def part2(testcase: str):
    # join all testcases
    everything = re.sub(r"[^a-zA-Z?]", "", testcase)
    return get_row_min_instructions(everything)
