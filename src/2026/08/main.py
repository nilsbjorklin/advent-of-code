import os
from typing import Callable

def get_data(file_name: str = 'data') -> list[str]:
    return [line.strip() for line in open(f"{os.path.dirname(__file__)}/{file_name}", "r").readlines()]
example_data = get_data("data_example")
data = get_data()

def parse_data(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])
    return seed, start, length

def extend_password(data: tuple[str, int, int], req_len: int) -> str:
    password = data[0]
    step = 0
    while password.__len__() < req_len:
        password = password + password[step:step*2 + 1][::-1]
        step += 1
    return password


def part_1(lines: list[str]) -> str:
    data = parse_data(lines)
    [_seed, start, length] = data
    password = extend_password(data, start + length)
    
    
    return password[start - 1: start - 1 + length]

def run_part(run: Callable[[list[str]], str], expected_result: str) -> str:
    example_result = run(example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return run(data)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, 'dceacbed'))