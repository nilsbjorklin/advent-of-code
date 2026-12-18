from typing import Callable

order: list[str] = ['r', 'o', 'y', 'g', 'b', 'v']

def distance_to_next(position: int, instruction: str) -> int:
    target = order.index(instruction)
    distance = target - position
    if distance <= 0:
        return distance + 6
    return distance

def part_1(input_data: str) -> int:
    position = 0
    for char in input_data:
        relative_position = position % order.__len__()
        position = position + distance_to_next(relative_position, char)
    return position

def run_part(run: Callable[[str], int], examples: dict[str, int]) -> int:
    for instruction in examples:
        expected_result = examples[instruction]
        example_result = run(instruction)
        if( example_result != expected_result):
            raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    lines = open("src/2026/02/data", "r").read().strip()
    return run(lines)

if __name__ == "__main__":
    print('part 1', run_part(part_1, {'obbvb': 16, 'roygbv': 11, 'vbgyor': 30, 'vvvvvv': 35}))