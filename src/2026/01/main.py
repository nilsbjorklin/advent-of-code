from functools import reduce
from typing import Callable

def parse_input(input_data: list[str]) -> list[int]:
    counts: dict[str, int] = {}
    for value in input_data:
        counts[value.strip()] = (counts.get(value.strip()) or 0) + 1
    if max([int(key.strip()) for key in counts]) > 1000:
        raise ValueError('invalid value')
    for value in counts:
        counts[value.strip()] = (counts.get(value.strip()) or 0) + 1
    return sorted([counts[key]*1000 + int(key.strip()) for key in counts])

def result(values: list[int]) -> int:
    return reduce(lambda a, b: a * b, [value % 1000 for value in values])

def part_1(input_data: list[str]) -> int:
    return result(parse_input(input_data)[-3:])

def part_2(input_data: list[str]) -> int:
    return result(parse_input(input_data)[:3])

def run_part(run: Callable[[list[str]], int], expected_result: int) -> int:
    example_lines = open("src/2026/01/data_example", "r").readlines()
    example_result = run(example_lines)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    lines = open("src/2026/01/data", "r").readlines()
    return run(lines)

if __name__ == "__main__":
    print('part 1', run_part(part_1, 186276))
    print('part 1', run_part(part_2, 193050))