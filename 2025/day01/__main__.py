from pathlib import Path


def solve(filename):
    base = Path(__file__).resolve().parent
    text = (base / filename).read_text(encoding='utf-8')
    lines = text.splitlines()
    part1 = 0
    part2 = 0
    current = 50
    for line in lines:
        count = int(line[1:])
        before = current
        if line[0] == "L":
            current -= count
        else:
            current += count
        if current <= 0:
            if before == 0:
                part2 -= 1
            part2 += 1 + abs(current) // 100
        elif current > 99:
            part2 += current // 100
        current = current % 100
        if current < 0:
            current += 100
        if current == 0:
            part1 += 1
    print(f"{filename} - {part1} / {part2}")


if __name__ == "__main__":
    solve("sample.txt")
    solve("input.txt")
