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

def part_2(input_data: str) -> int:
    position = 0
    counts: dict[str, int] = {}
    for value in input_data:
        counts[value.strip()] = (counts.get(value.strip()) or 0) + 1
    unique = set(counts)
    result = 0
    while unique.__len__():
        distances = {k:distance_to_next(position, k) for k in unique}
        index = list(distances.values()).index(max(distances.values()))
        key = list(distances.keys())[index]
        result = result + distances[key] + (counts[key] - 1) * 6
        position = order.index(key)
        unique.remove(key)
    return result

def run_part(run: Callable[[str], int], examples: dict[str, int]) -> int:
    for instruction in examples:
        expected_result = examples[instruction]
        example_result = run(instruction)
        if( example_result != expected_result):
            raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    lines = open("src/2026/02/data", "r").read().strip()
    return run(lines)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, {'obbvb': 16, 'roygbv': 11, 'vbgyor': 30, 'vvvvvv': 35}))
    print('part 2:', run_part(part_2, {'rybryb': 32, 'vrvbvg': 33, 'groovyyoyo': 55, 'roygbvroygbvroygbv': 103}))