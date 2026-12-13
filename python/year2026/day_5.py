import re


def calc(state: int, opr: str):
    # [bksp] - delete
    if opr == 'bksp':
        return state // 10
    # [oct] - ot octal
    if opr == 'oct':
        res = 0
        mult = 1
        cur = state
        while cur != 0:
            res += (cur % 8) * mult
            mult *= 10
            cur //= 8
        return res

    # [*A] - multiply
    if opr[0] == '*':
        return state * int(opr[1:])
    # [/A] - divide
    if opr[0] == '/':
        return state // int(opr[1:])
    # [A->B] - replace
    if '->' in opr:
        [x, y] = opr.split('->')
        return int(str(state).replace(x, y))
    # [A] - append
    if state == 0:
        return int(opr)
    else:
        return state * 10 + int(opr)


def permutate(all: list[str], n: int):
    results: list[list[str]] = []
    for x in range(len(all)):
        results.append([all[x]])
        for y in range(len(all)):
            results.append([all[x], all[y]])
            for z in range(len(all)):
                results.append([all[x], all[y], all[z]])
    return results


def part1(testcase: str):
    oprs = re.findall(r"\[([^\]]*)\]", testcase)

    result: set[int] = set()
    permutations = permutate(oprs, 3)
    for p in permutations:
        state = 0
        for opr in p:
            state = calc(state, opr)
        if state > 0:
            result.add(state)
    return sum(result)


def part2(testcase: str):
    """
    Loop detection - its go over each button and press,
        if the results alrady in the set we ignore.
        else we add the new number to the set and run again
    """
    oprs = re.findall(r"\[([^\]]*)\]", testcase)
    result: set[int] = {0}
    found: set[int] = {0}   # start point

    # As long as we have nodes to run on
    while found:
        next_found: set[int] = set()
        for state in found:
            new_states = [calc(state, opr) for opr in oprs]
            new_states = [x for x in new_states if x < 10000 and x not in result]
            next_found.update(new_states)
            result.update(new_states)
        found = next_found
    return sum(result)
