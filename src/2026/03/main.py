from typing import Callable

def parse_input(input_data: list[str]) -> list[list[int]]:
    lines: list[list[int]] = []
    for line in input_data:
        trees_in_line: list[int] = []
        for (colIndex, char) in enumerate(line):
            if(char == '#'): trees_in_line.append(colIndex)
        lines.append(trees_in_line)
    return lines

def check_square(lines: list[list[int]], line: int, col: int, size: int) -> bool:
    if not line + size < lines.__len__(): return False
    line2 = lines[line + size]
    return col in line2 and col + size in line2

def part_1(input_data: list[str]) -> int:
    result = 0
    lines = parse_input(input_data)
    for (lineIndex, line) in enumerate(lines):
        for (colIndex, startCol) in enumerate(line):
            for endCol in line[colIndex + 1:]:
                size = endCol - startCol
                if check_square(lines, lineIndex, startCol, size): result = result + 1
    return result

part_1_example_results = [1, 2, 5, 30]

def verifyExample(run: Callable[[list[str]], int], input_data: list[str], expected_result: int) -> None:
    example_result = run(input_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}', input_data)

def run_part(run: Callable[[list[str]], int]) -> int:
    part_1_examples = open("src/2026/03/data_example", "r").read().split('\n\n\n')
    for (index, examples) in enumerate(part_1_examples):
        for example in examples.split('\n\n'):
            verifyExample(run, example.splitlines(), part_1_example_results[index])
    return run(open("src/2026/03/data", "r").readlines())

if __name__ == "__main__":
    print('part 1:', run_part(part_1))