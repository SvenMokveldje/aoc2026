from enum import Enum

import pytest

EXAMPLE= """\
rybryb"""

COLORS = ["r", "o", "y", "g", "b", "v"]

def part1(text: str) -> int:
    total = 0


    last_color = "r"
    for line in text.splitlines():
        program = list(line)
        
        for char in program:
            index = COLORS.index(char)
            last_color_index = COLORS.index(last_color)

            difference = (index - last_color_index)%6
            if difference == 0:
                difference = 6
            total += difference
            # print(index, last_color_index,difference)
            last_color = char
            
                

    return total

def part2(text: str) -> int:
    total = 0
    
    last_color = "r"
    for line in text.splitlines():
        program = list(line)
        while len(program) > 0:
            max_range = -1
            top_index = 0

            for i, char in enumerate(program):
                index = COLORS.index(char)
                last_color_index = COLORS.index(last_color)
    
                difference = (index - last_color_index)%6
                if difference == 0:
                    difference = 6

                if difference > max_range:
                    max_range = difference
                    top_index = i

                if max_range == 6:
                    break

            last_color = program[top_index]
            program.pop(top_index)
            
            total += max_range
            print(max_range)
    
    return total

@pytest.mark.parametrize("func, text, expected", [
        (part1, EXAMPLE, 16), 
    (part2, EXAMPLE, 32),
])
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input2.txt") as f:
           text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))

if __name__ == "__main__":
    main()

# Run with uv run days/day2.py
# Run test with uv run pytest days/day2.py -k part1
