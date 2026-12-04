def part1(testcase: str):
    grid = [list(line) for line in testcase.splitlines()]
    n = len(grid)

    count = 0

    # for each row
    for i in range(n):
        # Get candidates x,y on the same row
        trees_found: list[int] = []
        candidates: list[tuple[int, int]] = []
        for j in range(n):
            if grid[i][j] != '#':
                continue
            candidates = candidates + list((x, j) for x in trees_found)
            trees_found.append(j)
        # Check each candidate for the i + d row
        for x, y in candidates:
            d = y - x
            if i + d < n and grid[i + d][x] == '#' and grid[i + d][y] == '#':
                count += 1
    return count
