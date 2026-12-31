import os
from typing import Callable

def get_data(file_name: str = 'data') -> list[str]:
    return [line.strip() for line in open(f"{os.path.dirname(__file__)}/{file_name}", "r").readlines()]
example_data = get_data("data_example")
data = get_data()

def handle_instruction(value: int, instruction: str) -> int:
    parts = instruction.split(' if ')
    if(condition_applies(value, parts)):
        instruction_parts = parts[0].split(' ')
        operator = instruction_parts[3]
        return value + int(instruction_parts[4]) if operator == '+' else int(instruction_parts[2]) - value
    return value

def condition_applies(value: int, parts: list[str]) -> bool:
    if parts.__len__() > 1:
        condition_parts = parts[1].split(' ')
        operator = condition_parts[1]
        condition_value = int(condition_parts[2])
        return value < condition_value if operator == '<' else value > condition_value
    return True

def part_1(item_number: int, instructions: list[str]) -> int:
    value = item_number
    for instruction in instructions:
        value = handle_instruction(value, instruction)
    return value

def run_part(run: Callable[[int, list[str]], int], item_number: int, expected_result: int) -> int:
    example_result = run(item_number, example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return run(item_number, data)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, 2026, 3545))