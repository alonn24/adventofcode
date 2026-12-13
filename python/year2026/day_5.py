import re


def calc(state: int, opr: str):
    # [bksp] - delete
    if opr == 'bksp':
        return state // 10
    # [oct] - ot octal
    if opr == 'oct':
        res = 0
        cur = state
        while cur != 0:
            res = res * 10 + cur % 8
            cur = (cur - cur % 8) // 8
        return int("".join(reversed(str(res))))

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
    result: set[int] = set()
    oprs = re.findall(r"\[([^\]]*)\]", testcase)
    permutations = permutate(oprs, 3)
    for p in permutations:
        state = 0
        for opr in p:
            state = calc(state, opr)
        if state > 0:
            result.add(state)
    return sum(result)
