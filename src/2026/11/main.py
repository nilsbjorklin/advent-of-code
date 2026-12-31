import os
from typing import Callable

def get_data(file_name: str = 'data') -> list[str]:
    return [line.strip() for line in open(f"{os.path.dirname(__file__)}/{file_name}", "r").readlines()]
example_data = get_data("data_example")
data = get_data()

def condition_applies(value: int, operator: str, condition_value: int) -> bool:
    return value < condition_value if operator == '<' else value > condition_value

def instruction_locations(targets: list[int], instruction: str) -> list[int]:
    return [
        result  
        for target in targets
        for result in instruction_location(target, instruction)
     ]

def instruction_location(target: int, instruction: str) -> list[int]:
    parts = instruction.split(' if ')
    instruction_parts = parts[0].split(' ')
    instruction_operator = instruction_parts[3]
    operation_result = (target - int(instruction_parts[4]) if instruction_operator == '+' else int(instruction_parts[2]) - target)
    results: list[int] = []
    if parts.__len__() == 1:
        results.append(operation_result)
    else:
        [operator, condition_value] = parts[1].split(' ')[1:]
        if condition_applies(operation_result, operator, int(condition_value)):
            results.append(operation_result)
        if not condition_applies(target, operator, int(condition_value)):
            results.append(target)
    for result in results:
        verify = part_1(result, [instruction])
        if verify != target:
            print(f'{instruction}\nInvalid result {result} produces {verify} and not {target}')
            raise ValueError()
        
    return results

def part_2(target: int, instructions: list[str]) -> int:
    targets = [target]
    for index, instruction in enumerate(reversed(instructions)):
        targets = list(set(instruction_locations(targets, instruction)))
        if targets.__len__() == 0:
            print(f'No result was produced')
            raise ValueError()
        else:
            print(f'{index + 1}/{instructions.__len__()} | length: {targets.__len__()}')
    return targets.__len__()

def part_1(item_number: int, instructions: list[str]) -> int:
    def should_calculate(value: int, parts: list[str]) -> bool:
        if parts.__len__() > 1:
            [operator, condition_value] = parts[1].split(' ')[1:]
            return condition_applies(value, operator, int(condition_value))
        return True
    value = item_number
    for instruction in instructions:
        parts = instruction.split(' if ')
        if(should_calculate(value, parts)):
            instruction_parts = parts[0].split(' ')
            operator = instruction_parts[3]
            value = value + int(instruction_parts[4]) if operator == '+' else int(instruction_parts[2]) - value 
    return value

def run_part(run: Callable[[int, list[str]], int], item_number: int, expected_result: int) -> int:
    example_result = run(item_number, example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return run(item_number, data)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, 2026, 3545))
    print('part 2:', run_part(part_2, 2026, 40))