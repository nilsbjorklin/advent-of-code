from functools import reduce
import re

def parse(lines: list[str]) -> list[list[int]]:
    return [list(map(int, re.findall(r'\d+', line))) for line in lines]

def calculate_column(numbersLists: list[list[int]], index: int, operations: str) -> int:
    return reduce(lambda a, b: a * b if re.findall(r'\*|\+', operations)[index] == '*' else a + b, [numberList[index] for numberList in numbersLists])

def run(lines: list[str]) -> int:
    numbersLists = parse(lines[:-1])
    subLength = len(numbersLists[0])
    return sum( calculate_column(numbersLists, index, lines[-1]) for index in range(0, subLength) )
    
if __name__ == "__main__":
    example_lines = open("src/2025/06/data_example", "r").readlines()
    example_result = run(example_lines)
    if( example_result != 4277556):
        raise ValueError(f'Expected example result to be 4277556 but got {example_result}')
    lines = open("src/2025/06/data", "r").readlines()
    print('Result:', run(lines))