import math


def parse_input(raw: str) -> list[int]:
    return [int(line) for line in raw.strip().splitlines()]

def count(data: list[int]) -> dict[int, int]:
    count_map: dict[int, int] = {}
    for number in data:
        current_count_for_number = count_map.get(number)
        if current_count_for_number is not None:
            count_map[number] = current_count_for_number + 1
        else:
            count_map[number] = 1

    return count_map

def get_three_extremum(count: dict[int, int], reverse = False) -> int:
  return math.prod(sorted(count, key=count.get, reverse=reverse)[:3])


def part_one(count: dict[int, int]) -> int:
  return get_three_extremum(count, reverse=True)

def part_two(count: dict[int, int]) -> int:
    return get_three_extremum(count)

def main() -> None:
    input_path = "inputs/day01.txt"
    raw = open(input_path).read()
    data = parse_input(raw)

    count_map = count(data)

    print(part_one(count_map))
    print(part_two(count_map))

if __name__ == "__main__":
    main()