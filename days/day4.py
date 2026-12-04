import pytest

EXAMPLE = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

def part1(text: str) -> int:
    total = 0
    for line in text.splitlines():
        for i in range(1, len(line) + 1):
            ok = True
            for j in range(i):
                part = line[j::i]
                diff_chars = {char for char in part if char != "?"}
                if len(diff_chars) > 1:
                    ok = False

            if ok:
                total += i
                break
        
    return total


def part2(text: str) -> int:
    total = 0

    barcode = ""
    for line in text.splitlines():
        barcode += line

    for i in range(1, len(barcode) + 1):

        ok = True
        for j in range(i):
            part = barcode[j::i]
            diff_chars = {char for char in part if char != "?"}
            if len(diff_chars) > 1:
                ok = False

        if ok:
            total += i
            break
    
    print(barcode)
    return total


@pytest.mark.parametrize("func, text, expected", [
    (part1, EXAMPLE, 16),
    (part2, EXAMPLE, 16),
])
def test_example(func, text, expected):
    assert func(text) == expected


def main() -> None:
    with open("inputs/input4.txt") as f:
        text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))


if __name__ == "__main__":
    main()

# Run:  make run DAY=4
# Test: make test DAY=4
