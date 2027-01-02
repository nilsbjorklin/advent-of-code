import os
from typing import Callable

def get_data(file_name: str = 'data') -> list[str]:
    return open(f"{os.path.dirname(__file__)}/{file_name}", "r").read().strip().split(' ')
example_data = get_data("data_example")
data = get_data()

def perform_operation(value: int, operation: str) -> int:
    def calculate(value: int, operation: str) -> int:
        if '*' in operation:
            return int(operation[2]) * value
        if '/' in operation:
            return  value // int(operation[2])
        if '->' in operation:
            return  int(str(value).replace(operation[1], operation[4]))
        if operation == '[oct]':
            return  int(oct(value).split('o')[1])
        if operation == '[bksp]':
            return  int(str(value)[:-1] or 0)
        return int(str(value) + operation[1])
    result = calculate(value, operation)
    return value if result > 9999 else result

def calculate_combinations(operations: list[str], limit:int|None = None) -> set[int]:
    numbers_found = set([0])
    numbers_checked: set[int] = set()
    counter = 0
    while diff := numbers_found.difference(numbers_checked):
        counter += 1
        if limit and counter > limit:
            break
        numbers_checked.update(diff)
        numbers_found.update({perform_operation(value, operation) for value in diff for operation in operations})
    return numbers_found

def part_1(operations: list[str]) -> int:
    return sum(calculate_combinations(operations, 3))

def part_2(operations: list[str]) -> int:
    return sum(calculate_combinations(operations))

def run_part(run: Callable[[list[str]], int], expected_result: int) -> int:
    example_result = run(example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return run(data)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, 4268))
    print('part 2:', run_part(part_2, 35332647))