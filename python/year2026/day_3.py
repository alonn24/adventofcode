type Point = tuple[int, int]


def part1(testcase: str):
    grid = [list(line) for line in testcase.splitlines()]
    n = len(grid)

    count = 0

    # for each row
    for i in range(n):
        # Get candidates on the same row
        trees_found: list[int] = []
        candidates: list[Point] = []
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


type Vector = tuple[int, int]


# def is_in_grid(x: int, y: int): return 0 <= x < n and 0 <= y < n
def get_vector(p1: Point, p2: Point): return (p2[0] - p1[0], p2[1] - p1[1])
def get_next_point(p: Point, v: Vector): return (p[0] + v[0], p[1] + v[1])
def rotate_vector(v: Vector): return (-v[1], v[0])
def to_key(*points: Point): return ','.join(f"{p[0]},{p[1]}" for p in sorted(points))


def part2(testcase: str):
    grid = [list(line) for line in testcase.splitlines()]
    n = len(grid)
    def is_tree(p: Point): return 0 <= p[0] < n and 0 <= p[1] < n and grid[p[1]][p[0]] == '#'

    # get a list of points as x,y coordinates
    trees: list[Point] = []
    for x in range(n):
        for y in range(n):
            if grid[y][x] == '#':
                trees.append((x, y))
    count = 0
    seen: set[str] = set()
    for i, p1 in enumerate(trees):
        # For all next trees
        for j in range(i + 1, len(trees)):
            p2 = trees[j]

            # Same column is not a candidate
            if p1[0] == p2[0]:
                continue
            vec = get_vector(p1, p2)
            p3 = get_next_point(p2, rotate_vector(vec))
            p4 = get_next_point(p3, rotate_vector(rotate_vector(vec)))
            if to_key(p1, p2, p3, p4) in seen:
                continue
            if is_tree(p3) and is_tree(p4):
                count += 1
                seen.add(to_key(p1, p2, p3, p4))
    return count
