from collections import deque
from itertools import product
import pytest

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def part1(text: str) -> int:
    values = set()
    for line in text.splitlines():
        buttons = line.split()
        
        for but in product(buttons, repeat=3):
            value = 0
            value = get_value(value, but[0])
            value = get_value(value, but[1])
            value = get_value(value, but[2])
            
            values.add(value)
            
    return sum(val for val in values)

def get_value(value: int, button: str) -> int:
    start = button.index("[") + 1
    end = button.index("]", start)

    but = button[start:end]

    if but == "bksp":
        value_str = str(value)
        if len(value_str) == 1:
            return 0

        value_str = value_str[:len(value_str)-1]
        return int(value_str)

    if but == "oct":
        return int(oct(value)[2:])

        

    if "->" in but:
        left, _, right = but.partition("->")
        value_str = str(value)

        new_str = ""
        for i, val in enumerate(value_str):
            if val == left:
                new_str += right
            else:
                new_str += val

        return int(new_str)
    if "/" in but:
        val = but[-1]
        return value // int(val)
    
    if "*" in but:
        val = but[-1]
        return value * int(val)

    if value == 0:
        return int(but)

    new_str = ""
    new_str += str(value)
    new_str += but
    return int(new_str)
    
    

def part2(text: str) -> int:
    total = 0
    for line in text.splitlines():
        buttons = line.split()
        seen = {0}
        queue = deque([0])

        while queue:
            value = queue.popleft()
            for button in buttons:
                new_value = get_value(value, button)
                if len(str(new_value)) > 4:
                    continue

                if new_value not in seen:
                    seen.add(new_value)
                    queue.append(new_value)
            
        total += sum(seen)

    return total

@pytest.mark.parametrize("func, text, expected", [
    (part1, EXAMPLE, 4268),
    (part2, EXAMPLE, 35332647),
])
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input5.txt") as f:
        text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))


if __name__ == "__main__":
    main()

# Run:  make run DAY=5
# Test: make test DAY=5
