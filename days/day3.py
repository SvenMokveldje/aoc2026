
import pytest

EXAMPLE = """\
#######
#######
#######
#######
#######
#######
#######
"""

def part1(text: str) -> int:
    total = 0

    trees = []
    for y, line in enumerate(text.splitlines()):
        row = []
        for x, char in enumerate(line):
            row.append(char)

        trees.append(row)

    half = len(trees) // 2
    print(trees[: half + 1])
    for y, row in enumerate(trees):
        for x, tree in enumerate(row):
            if tree == "#":
                for i in range(1, len(row)):
                    if 0 <= x + i < len(row) and 0 <= y + i < len(trees):
                        if (
                            trees[y + i][x] == "#"
                            and trees[y + i][x + i] == "#"
                            and row[x + i] == "#"
                        ):
                            total += 1

        print("\n")

    return total


def part2(text: str) -> int:
    total = 0

    trees = []
    for y, line in enumerate(text.splitlines()):
        row = []
        for x, char in enumerate(line):
            row.append(char)

        trees.append(row)

    def is_tree(y, x):
        return 0 <= y < len(trees) and 0 <= x < len(trees[y]) and trees[y][x] == "#"

    for y, row in enumerate(trees):
        for x, tree in enumerate(row):
            if tree == "#":
                for i in range(1, len(row)):
                    for j in range(len(trees)):
                        if (
                            is_tree(y + i, x + j)
                            and is_tree(y - j, x + i)
                            and is_tree(y + i - j, x + i + j)
                        ):
                            total += 1

    return total


@pytest.mark.parametrize(
    "func, text, expected",
    [
        # (part1, EXAMPLE, 2),
        (part2, EXAMPLE, 196),
    ],
)
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input3.txt") as f:
        text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))


if __name__ == "__main__":
    main()

# Run:  make run DAY=3
# Test: make test DAY=3
