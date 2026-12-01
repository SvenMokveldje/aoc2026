import pytest

EXAMPLE = """\
"""


def part1(text: str) -> int:
    total = 0
    for line in text.splitlines():
        pass
    return total


def part2(text: str) -> int:
    total = 0
    for line in text.splitlines():
        pass
    return total


@pytest.mark.parametrize("func, text, expected", [
    (part1, EXAMPLE, 0),
    # (part2, EXAMPLE, 0),
])
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input__DAY__.txt") as f:
        text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))


if __name__ == "__main__":
    main()

# Run:  make run DAY=__DAY__
# Test: make test DAY=__DAY__
