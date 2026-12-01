import pytest

EXAMPLE= """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

def part1(text: str) -> int:
    total = 1

    seen: dict[int, int] = {}
    for line in text.splitlines():
        num = int(line)
        if num not in seen:
            seen[num] = 1
        else:
            seen[num] += 1

    sort_val = sorted(seen, key=lambda k: seen[k], reverse=True)   
    
    total *= sort_val[0] * sort_val[1] * sort_val[2]
    
    return total

def part2(text: str) -> int:
    total = 1

    seen: dict[int, int] = {}
    for line in text.splitlines():
        num = int(line)
        if num not in seen:
            seen[num] = 1
        else:
            seen[num] += 1

    sort_val = sorted(seen, key=lambda k: seen[k])   
    
    total *= sort_val[0] * sort_val[1] * sort_val[2]
    
    return total

@pytest.mark.parametrize("func, text, expected", [
    (part1, EXAMPLE, 186276), 
    (part2, EXAMPLE, 193050),
])
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input1.txt") as f:
           text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))

if __name__ == "__main__":
    main()

# Run with uv run days/day1.py
# Run test with uv run pytest days/day1.py -k part1
