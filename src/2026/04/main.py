from typing import Callable

def min_instruction(barcode: str) -> int:
    char_positions: dict[str, list[int]] = {char: [] for char in barcode}
    min_solution = max(char_positions.__len__(), 1)
    if '?' in char_positions:
        min_solution = min_solution - 1
        char_positions.pop('?')
    max_solution = barcode.__len__()
    if (min_solution < 2): return 1
    for (index, char) in enumerate(barcode):
        if not char == '?':
            if char in char_positions:
                char_positions[char].append(index)
            else:
                char_positions[char] = [index]
    for i in range(min_solution, max_solution):
        indexes: list[int] = [
            charIndex % i
            for char in char_positions
            for charIndex in {charIndex % i for charIndex in char_positions[char]}
        ]
        if indexes.__len__() == set(indexes).__len__():
            return i
    return max_solution

def part_1(barcodes: list[str]) -> int:
    return sum([min_instruction(barcode.strip()) for barcode in barcodes])


def run_part(run: Callable[[list[str]], int], expected_results: list[int]) -> int:
    barcodes = open("src/2026/04/data_example", "r").readlines()
    for (index, barcode) in enumerate(barcodes):
        expected_result = expected_results[index]
        example_result = min_instruction(barcode.strip())
        if( example_result != expected_result):
            raise ValueError(f'{barcode.strip()} Expected example result to be {expected_result} but got {example_result}')
    return run(open("src/2026/04/data", "r").readlines())

if __name__ == "__main__":
    print('part 1:', run_part(part_1, [3, 2, 5, 4, 1, 1]))